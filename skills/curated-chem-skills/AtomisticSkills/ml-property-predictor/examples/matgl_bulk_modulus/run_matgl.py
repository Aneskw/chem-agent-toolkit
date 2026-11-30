from pathlib import Path


import sys as _skill_sys

from pathlib import Path as _SkillPath

_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '../../scripts/_vendor').resolve()))



# Package-local upstream support.

import sys as _skill_sys

from pathlib import Path as _SkillPath

_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '../../scripts/_vendor').resolve()))

import importlib.util

import os
import argparse

import sys

import subprocess

import shutil







def _dataset_argument():
    parser = argparse.ArgumentParser(description="Run the property-prediction example on a supplied dataset")
    parser.add_argument("--dataset", required=True, help="JSON dataset in the training script schema")
    args = parser.parse_args()
    dataset = Path(args.dataset).expanduser().resolve()
    if not dataset.is_file():
        parser.error("Dataset file does not exist")
    return str(dataset)

def run_matgl():

    base_dir = str(Path(__file__).resolve().parents[2])

    sys.path.insert(0, base_dir)



    script_path = os.path.join(

        base_dir,

                "scripts",

        "train_matgl_property.py",

    )

    data_path = _dataset_argument()

    out_dir = os.path.join(os.path.dirname(__file__), "matgl_results")



    cmd = [

        sys.executable,

        script_path,

        "--data_path",

        data_path,

        "--target_property",

        "bulk_modulus",

        "--epochs",

        "25",

        "--batch_size",

        "16",

        "--output_dir",

        out_dir,

    ]



    print(f"Running MatGL training: {' '.join(cmd)}")

    subprocess.run(cmd, check=True)



    # Reload validation script

    print("\n--- MatGL Inference Prediction Accuracy ---")

    from src.utils.mlips.matgl.matgl_wrapper import MatGLWrapper

    import json

    from pymatgen.core import Structure

    import numpy as np



    data = json.load(open(data_path))

    atoms = [Structure.from_dict(d["structure"]) for d in data[:5]]

    props = [d["bulk_modulus"] for d in data[:5]]



    wrapper = MatGLWrapper(model_name="custom", device="cpu")

    wrapper.load(model_path=os.path.join(out_dir, "matgl_model"))



    # The pretrained CHGNet head is extensive; training divides its output by the

    # atom count for an intensive target, so the reload check does the same.

    per_atom = not getattr(wrapper.model, "is_intensive", True)

    for i, struct in enumerate(atoms):

        res = wrapper.static_calculation(struct)

        val = res["property_prediction"]

        if isinstance(val, (list, np.ndarray)):

            val = val[0]

        pred = float(val) / (len(struct) if per_atom else 1)

        print(f"Sample {i}: Target = {props[i]:.2f}, Prediction = {pred:.2f}")



    # Cleanup large checkpoint binaries

    print("\nCleaning up intermediate PyTorch Lightning checkpoint files...")

    ckpt_dir = os.path.join(out_dir, "checkpoints")

    if os.path.exists(ckpt_dir):

        shutil.rmtree(ckpt_dir)



    log_dir = os.path.join(out_dir, "lightning_logs")

    if os.path.exists(log_dir):

        shutil.rmtree(log_dir)

    print("MatGL evaluation fully complete.")





if __name__ == "__main__":
    _dataset_argument()  # Validate input and handle --help before probing heavy dependencies.

    if importlib.util.find_spec("matgl") is None:

        print("Restarting MatGL test in the 'mlip' environment...")

        here = os.path.dirname(os.path.abspath(__file__))

        launcher = str(Path(__file__).resolve().parents[2] / "scripts/_vendor/venv/run")

        subprocess.run(["bash", launcher, "mlip", "python", __file__, *sys.argv[1:]], check=True)

    else:

        run_matgl()

