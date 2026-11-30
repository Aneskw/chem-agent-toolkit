---
name: mat-dielectric-response
description: Calculate frequency-dependent dielectric response using atomate2 OpticsMaker and VASP.
metadata:
  category:
  - materials
  venv:
  - cpu
---

Resolve `${CLAUDE_SKILL_DIR}` to the directory containing this file. When running Bash commands from that directory, set `export CLAUDE_SKILL_DIR="$PWD"`.

## Local execution

Run from the package directory in the upstream scientific environment. The package-local `scripts/_vendor/venv/run` contains the upstream Linux/container launcher and environment specifications; use it to prepare the required environment. The `scripts/_vendor/src` tree contains the required tool implementations and shared modules. Configure model weights, API keys and scientific executables for the selected method.

## Package use

For shell execution, use `python scripts/run_tool.py SERVER TOOL key=value ...` from this package. The named server implementations and their local Python dependencies are bundled. Install the third-party Python/model dependencies for the upstream environment first.


# Dielectric Response

<!-- mcp-tools-note -->
> [!NOTE]
> Steps written `server.tool` are MCP tool calls: `base.search_materials_project_by_formula` is the `search_materials_project_by_formula`
> tool of the `base` server (`mcp__base__search_materials_project_by_formula`, or
> `mcp__plugin_atomistic-skills_base__search_materials_project_by_formula` when installed as a plugin).
> Without a connected server, run the same tools from the shell. Tools named in
> one command share a process, so a model loaded by `load_model` stays loaded:
>
> ```bash
> python ${CLAUDE_SKILL_DIR}/scripts/run_tool.py base search_materials_project_by_formula key=value
> python ${CLAUDE_SKILL_DIR}/scripts/run_tool.py atomate2 run_atomate2_vasp_calculation key=value
> ```

## Goal

To calculate the frequency-dependent dielectric response of a crystalline material using atomate2's `OpticsMaker` and VASP. This includes:

- The independent-particle real and imaginary dielectric functions
- Optical spectra written by the VASP optics workflow
- Post-processing and visualization of the dielectric response

This skill is based on atomate2's optics workflow, which is a flow maker analogous to the band structure workflow.

## Instructions

### 1. Obtain or Prepare the Input Structure

Start with a well-relaxed crystalline structure in CIF or POSCAR format. You can:

- Search Materials Project using the [`base.search_materials_project_by_formula`](scripts/_vendor/src/mcp_server/base_server.py) tool
- Use a structure from previous calculations
- Create a structure manually using pymatgen or ASE

> [!IMPORTANT]
> The optics workflow assumes a good relaxed bulk structure. Relax the structure first if needed; poor structures will give unreliable optical spectra.

### 2. Run the Optics Workflow

Use the `atomate2` MCP tool with `calculation_type="optics"`:

```python
atomate2.run_atomate2_vasp_calculation(
    structures_path="structure.cif",        # Input structure file
    output_dir="./optics_results",          # Output directory
    calculation_type="optics",              # Atomate2 optics workflow
    preset_type="omat",                     # VASP preset (omat, mp, matpes-pbe, matpes-r2scan)
    execution_mode="remote",                # "local" or "remote"
    remote_settings={                       # Required for remote execution
        "project": "<your_jobflow_project>",
        "worker": "<your_worker>"
    }
)
```

The workflow automatically:
1. Runs a static calculation to obtain the charge density
2. Runs the optics calculation to compute the dielectric spectrum

If you need to tune optics settings such as `NBANDS`, `NEDOS`, or `CSHIFT`, pass them through `config`:

```python
atomate2.run_atomate2_vasp_calculation(
    structures_path="structure.cif",
    output_dir="./optics_results",
    calculation_type="optics",
    preset_type="omat",
    config={
        "NBANDS": 64,
        "NEDOS": 2000,
        "CSHIFT": 0.1,
    },
    execution_mode="local"
)
```

### 3. Post-Process and Visualize Results

After the calculation completes, parse the results and generate a dielectric-response plot:

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu python ${CLAUDE_SKILL_DIR}/scripts/plot_dielectric.py \
    optics_results \
    --output dielectric_function.png \
    --mode average
```

The script will:

- Parse `vasprun.xml(.gz)` from the atomate2 optics job
- Extract the dielectric spectrum
- Plot the real and imaginary dielectric response

For anisotropic systems, plot the diagonal tensor components separately:

```bash
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu python ${CLAUDE_SKILL_DIR}/scripts/plot_dielectric.py \
    optics_results \
    --output dielectric_components.png \
    --mode diagonal
```

### 4. Manual Inspection of Outputs

If you want to inspect the raw VASP outputs directly, check:

- `vasprun.xml` or `vasprun.xml.gz`
- `OUTCAR`

Search `OUTCAR` for:

- `frequency dependent IMAGINARY DIELECTRIC FUNCTION`
- `frequency dependent REAL DIELECTRIC FUNCTION`
- `MACROSCOPIC STATIC DIELECTRIC TENSOR`

If you need the static dielectric tensor rather than the frequency-dependent spectrum, search `OUTCAR` for `MACROSCOPIC STATIC DIELECTRIC TENSOR`.

## Examples

### Silicon Carbide Optical Dielectric Response

```text
# 1. Prepare a relaxed SiC structure

# 2. Run optics workflow
atomate2.run_atomate2_vasp_calculation(
    structures_path="SiC.cif",
    output_dir="./SiC_optics",
    calculation_type="optics",
    preset_type="omat",
    config={
        "NBANDS": 64,
        "NEDOS": 2000,
        "CSHIFT": 0.1,
    },
    execution_mode="local"
)

# 3. Plot results
bash ${CLAUDE_SKILL_DIR}/scripts/_vendor/venv/run cpu python ${CLAUDE_SKILL_DIR}/scripts/plot_dielectric.py \
    SiC_optics \
    --output SiC_dielectric.png \
    --mode average
```

See [examples/](examples/) for a SiC dielectric-response tutorial and example plot.

## Constraints

- **Structure Requirements**: Input must be a well-relaxed crystalline structure.
- **Workflow Scope**: This skill covers atomate2's `OpticsMaker` workflow for the frequency-dependent dielectric function.
- **Local-Field Effects**: Advanced manual `ALGO=CHI` local-field corrections are not part of the atomate2 optics workflow documented here.
- **VASP Setup**: Requires properly configured VASP and pseudopotentials.
- **Atomate2 Setup**: Requires atomate2, jobflow, and either local or remote execution configuration.
- **Environments**:
  - Optics calculation: `cpu`
  - Post-processing scripts: `cpu`
- **Convergence**:
  - Increase `NBANDS` until the optical spectrum is converged over the energy range of interest
  - Check sensitivity to `NEDOS`, `CSHIFT`, and k-point density
- **Band-Gap Limitation**: Semi-local DFT typically underestimates the absorption onset; use hybrid functionals or beyond-DFT methods for quantitative spectra.

---

**Author:** ChazzBM3
**Contact:** [musgrave@caltech.edu](mailto:musgrave@caltech.edu)


## Source

Adapted from [learningmatter-mit/AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills/blob/0aee5ec716616344a5420af74a6c43cf92fdc9ce/skills/mat-dielectric-response/SKILL.md) at `0aee5ec716616344a5420af74a6c43cf92fdc9ce`. Local changes cover package paths, required support files, and the selected workflow scope.

Upstream terms: [LICENSE](LICENSE).
