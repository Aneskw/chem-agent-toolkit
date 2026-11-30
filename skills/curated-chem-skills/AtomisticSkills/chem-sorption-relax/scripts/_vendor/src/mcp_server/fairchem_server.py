import os
import sys

# Add project root to sys.path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.utils.mcp_utils import setup_mcp_stdout, run_fastmcp_server

# Setup stdout redirection for MCP
mcp_pipe_binary = setup_mcp_stdout()

import logging
from mcp.server.fastmcp import FastMCP
from typing import Dict, Any, Optional, List, Union
from src.utils.serialization_utils import recursive_tolist
from src.utils.research_utils import get_current_research_dir

# Configure logging to go to the real stderr
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("FAIRCHEM")

# Global variables to hold state
wrapper: Optional[Any] = None


def _inference_mode_note(loaded_wrapper: Any) -> str:
    """
    Say whether UMA Nitro is actually running.

    fairchem downgrades to the merged-MoLE path whenever Nitro cannot serve the
    request (no CUDA, a checkpoint outside its MD5 allowlist, a GPU whose
    compute capability differs from the one current at import, batched input),
    and only logs a warning. The slowdown is large enough that a caller should
    see it in the tool result rather than in a server log.

    The note is only meaningful for a checkpoint Nitro can serve. Every model is
    handed the same ``inference_settings`` preset, so an ESEN checkpoint or an
    older UMA release also comes back with ``nitro`` unset by fairchem's
    fallback — but those never had the speedup to lose, and reporting a
    "fallback" for them would be a false alarm rather than information.
    """
    # Nitro serves only uma-s-1p2p1 (fairchem's NITRO_CHECKPOINT) and the
    # fine-tunes that keep its UMA-S-1.2.1 model_id, so the name is the gate.
    model_name = str(getattr(loaded_wrapper, "model_name", ""))
    if not model_name.lower().startswith("uma-s-1p2p1"):
        return ""

    settings = getattr(
        getattr(loaded_wrapper, "model", None), "inference_settings", None
    )
    nitro = getattr(settings, "nitro", None)
    if nitro is True:
        return " Inference mode: nitro."
    if nitro is False:
        return (
            " Inference mode: NOT nitro — fairchem fell back to the merged-MoLE "
            "path (needs CUDA plus a checkpoint Nitro supports; see the "
            "load_model inference_settings docs for the fast path)."
        )
    return ""


@mcp.tool()
def load_model(
    model_name: str = "uma-s-1p2p1",
    device: str = "auto",
    task_name: Optional[str] = None,
    inference_settings: str = "default",
) -> str:
    """
    Load a FAIRCHEM model.

    Supported models include:
    - UMA (Universal): 'uma-s-1p2p1' (recommended default), 'uma-s-1p2', 'uma-s-1p1', 'uma-m-1p1'
    - UMA 1.2.1 fine-tunes, one task each: 'uma-s-1p2p1-ft-r2scan' (omat, r2SCAN,
      not spin-polarised) and 'uma-s-1p2p1-ft-d4rev' (omol, wB97M-D4rev)
    - ESEN (Organic/Molecular): 'esen-md-direct-all-omol', 'esen-sm-conserving-all-omol', 'esen-sm-direct-all-omol'
    - ESEN (Catalysis/OC25): 'esen-sm-conserving-all-oc25', 'esen-md-direct-all-oc25'
    - Fine-tuned checkpoint: provide the full path to an inference_ckpt.pt file

    Args:
        model_name: Name of the model to load (default: "uma-s-1p2p1").
                   Can also be a file path to a fine-tuned inference checkpoint
                   (e.g., "/path/to/inference_ckpt.pt" from fairchem CLI fine-tuning).
        device: Device to use ("auto", "cpu", "cuda").
        task_name: Optional task name for UMA multi-task models.
                  'omat' (default for bulk/periodic): Inorganic materials (PBE-level, OMat24 dataset).
                  'omol': Molecules and polymers (PBE-level).
                  'oc20': Heterogeneous catalysis / surface reactions (PBE-level).
                  'odac': Metal-Organic Frameworks / CO2 capture (PBE-level).
                  'omc': Molecular crystals (PBE-level).
        inference_settings: Preset name. "default"/"nitro" selects UMA Nitro, the
                  fast single-GPU engine — several times faster than the other
                  presets on small and mid-size systems, computing in TF32. It
                  needs a CUDA GPU and a checkpoint Nitro supports, and falls
                  back with a warning otherwise. Use "high-precision" for FP32,
                  or "multigpu" for multi-worker and batched inference. "turbo"
                  was renamed to "multigpu" and now raises.

    Returns:
        Confirmation message naming the inference mode actually in effect:
        Nitro falls back silently otherwise, and the fallback costs the speedup.

    CRITICAL: This tool must be called before using any other tool to load the model into memory.
    """
    global wrapper
    try:
        # Lazy import to speed up server startup and avoid timeout
        from src.utils.mlips.fairchem.fairchem_wrapper import FAIRCHEMWrapper

        wrapper = FAIRCHEMWrapper(
            model_name=model_name,
            device=device,
            task_name=task_name,
            inference_settings=inference_settings,
        )
        wrapper.load()
        return f"Successfully loaded FAIRCHEM model: {model_name}{_inference_mode_note(wrapper)}"
    except Exception as e:
        message = f"Error loading model: {str(e)}"
        if "401" in str(e) or "gated repo" in str(e):
            message += (
                "\nUMA checkpoints are gated on Hugging Face: request access at "
                "https://huggingface.co/facebook/UMA, then set HF_TOKEN (in "
                "~/.config/atomistic_skills.yaml or the environment) and reconnect "
                "the server."
            )
        return message


@mcp.tool()
def predict_structure(
    structure_data: Union[Dict[str, Any], str, List[Union[Dict[str, Any], str]]],
    use_nvalchemi: bool = False,
) -> Union[Dict[str, Any], List[Dict[str, Any]]]:
    """
    Predict energy, forces, and stress for a structure or a batch of structures.

    Args:
        use_nvalchemi: Opt in to experimental NValchemi batching (default False).
            Toolkit 0.2.0 dynamics has known correctness limits; see the NValchemi skill.
        structure_data: Single structure or batch (directory path, list of dicts/paths).

    Returns:
        Dict: {'energy': eV, 'forces': eV/A, 'stress': eV/Å³}
    """
    global wrapper
    if wrapper is None:
        return {"error": "Model not loaded. Please call load_model first."}

    return wrapper.static_calculation(structure_data, use_nvalchemi=use_nvalchemi)


@mcp.tool()
def get_info() -> Dict[str, Any]:
    """
    Get information about the current loaded model.
    """
    global wrapper
    if wrapper is None:
        return {"status": "no_model_loaded"}
    return wrapper.get_model_info()


@mcp.tool()
def relax_structure(
    structure_data: Union[Dict[str, Any], str, List[Union[Dict[str, Any], str]]],
    fmax: float = 0.02,
    steps: int = 500,
    optimizer: str = "FIRE",
    relax_cell: bool = True,
    output_dir: Optional[str] = None,
    extract_batch_results: bool = True,
    max_batch_atoms: Optional[int] = None,
    use_nvalchemi: bool = False,
) -> Dict[str, Any]:
    """
    Relax one or multiple structures using the loaded FAIRCHEM model.

    Args:
        use_nvalchemi: Opt in to experimental NValchemi batching (default False).
            Toolkit 0.2.0 dynamics has known correctness limits; see the NValchemi skill.
        structure_data: Single structure or batch (directory path, list of dicts/paths).
        fmax: Force convergence criterion (eV/Ang).
        steps: Maximum number of optimization steps.
        optimizer: Optimizer to use ("FIRE", "BFGS", "LBFGS").
        relax_cell: Whether to relax the unit cell (default: True).
        output_dir: Directory to save results. For batch mode, each structure gets a subdirectory.
        extract_batch_results: Whether to extract full trajectory / logs for all structures in batch mode.
        max_batch_atoms: Override the atom budget for the NValchemi inflight live batch.
            When None (default) the budget is estimated from free VRAM (~2 MB/atom).
            Set a smaller value (e.g. 300–500) on shared GPUs or for large models like UMA
            to avoid OOM.  Structures are processed in rolling windows of this size.

    Returns:
        For single: Dict with energy, trajectory_path, cif_path, json_path
        For batch: Dict with mode="batch", total_structures, successful, failed, results list
    """
    global wrapper
    if wrapper is None or not wrapper.is_loaded:
        return {"error": "Model not loaded. Please call load_model first."}

    try:
        # Simply delegate to base wrapper's unified relax_structure method
        return recursive_tolist(
            wrapper.relax_structure(
                structure_data=structure_data,
                fmax=fmax,
                steps=steps,
                optimizer=optimizer,
                relax_cell=relax_cell,
                output_dir=output_dir,
                extract_batch_results=extract_batch_results,
                max_batch_atoms=max_batch_atoms,
                use_nvalchemi=use_nvalchemi,
            )
        )
    finally:
        import gc
        import torch

        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()


@mcp.tool()
def run_md(
    structure_data: Union[Dict[str, Any], str, List[Union[Dict[str, Any], str]]],
    temperature: float = 300,
    steps: int = 1000,
    timestep: float = 1.0,
    ensemble: str = "nvt",
    log_interval: int = 10,
    pressure: float = 0.0,
    pressure_mask: Optional[List[int]] = None,
    output_dir: Optional[str] = None,
    monitor: bool = False,
    monitor_type: Optional[Union[str, List[str]]] = None,
    monitor_params: Optional[Dict[str, Any]] = None,
    supercell_min_length: Optional[float] = None,
    extract_batch_results: bool = True,
    use_nvalchemi: bool = False,
) -> Dict[str, Any]:
    """
    Run molecular dynamics simulation using MatCalc.

    Args:
        use_nvalchemi: Opt in to experimental NValchemi batching (default False).
            Toolkit 0.2.0 dynamics has known correctness limits; see the NValchemi skill.
        structure_data: Single structure or batch (directory path, list of dicts/paths).
        temperature: Temperature in Kelvin.
        steps: Number of steps.
        timestep: Timestep in fs.
        ensemble: Ensemble "nve", "nvt" (Nose-Hoover), or "npt" (NPT).
                  Also supports variants like "nvt_langevin", "nvt_andersen", "npt_berendsen", "npt_mtk".
        log_interval: Interval for logging to trajectory and logfile.
        pressure: Target pressure in bar (for NPT).
        pressure_mask: Mask for anisotropic NPT (e.g., [1, 0, 0] for 1D).
        output_dir: Directory to save results.
        monitor: Whether to enable automatic MD monitoring.
        monitor_type: Type of monitor ("melting", "explosion", "overshoot", "volume") or list of types.
        monitor_params: Optional dictionary of parameters for the monitors (e.g., {"upper_limit_ratio": 4.0}).
        supercell_min_length: Minimum length (Å) for each lattice vector. Automatically expands supercell.
        extract_batch_results: Whether to extract full trajectory / logs for all structures in batch mode.

    Returns:
        Dictionary with MD results (trajectory_path, final_structure).
    """
    global wrapper
    if wrapper is None or not wrapper.is_loaded:
        return {"error": "Model not loaded. Please call load_model first."}

    # Setup Directory
    if not output_dir:
        output_dir = str(get_current_research_dir() / "fairchem" / "md")
    os.makedirs(output_dir, exist_ok=True)

    try:
        # Run MD via wrapper's unified run_md (supports monitoring callbacks)
        result = wrapper.run_md(
            structure_data=structure_data,
            temperature=temperature,
            steps=steps,
            timestep=timestep,
            ensemble=ensemble,
            log_interval=log_interval,
            pressure=pressure,
            pressure_mask=pressure_mask,
            output_dir=output_dir,
            monitor=monitor,
            monitor_type=monitor_type,
            monitor_params=monitor_params,
            supercell_min_length=supercell_min_length,
            extract_batch_results=extract_batch_results,
            use_nvalchemi=use_nvalchemi,
        )

        return recursive_tolist(result)

    except Exception as e:
        import traceback

        traceback.print_exc(file=sys.stderr)
        return {
            "error": f"MD execution failed: {str(e)}",
            "traceback": traceback.format_exc(),
        }
    finally:
        import gc
        import torch

        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()


if __name__ == "__main__":
    run_fastmcp_server(mcp, mcp_pipe_binary)
