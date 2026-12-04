#!/usr/bin/env python3
"""Convert molecular structure files while preserving molecular connectivity."""
import argparse
import glob
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from rdkit import Chem
from rdkit.Chem import AllChem, rdDetermineBonds

FORMATS = {"mdl": "mol", "sd": "sdf", "smiles": "smi", "com": "gjf",
           "gaussian": "gjf", "mopac": "mop"}
DIRECT_INPUT = {"mol", "sdf", "smi", "pdb", "mol2", "xyz", "gjf"}
DIRECT_OUTPUT = {"mol", "sdf", "smi", "pdb", "xyz", "gjf"}


def canonical_format(value):
    value = value.lower().lstrip(".")
    return FORMATS.get(value, value)


def gaussian_records(path):
    """Read a single ordinary Cartesian Gaussian job, preserving charge/spin."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if any(line.strip().lower() == "--link1--" for line in lines):
        raise ValueError("Multiple Gaussian jobs require splitting the input first")
    route = next((i for i, line in enumerate(lines) if line.lstrip().startswith("#")), None)
    if route is None:
        raise ValueError("Missing Gaussian route section")
    i = route
    while i < len(lines) and lines[i].strip():
        i += 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    title = []
    while i < len(lines) and lines[i].strip():
        title.append(lines[i].strip())
        i += 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or not re.fullmatch(r"[+-]?\d+\s+[1-9]\d*", lines[i].strip()):
        raise ValueError("Expected Gaussian charge and multiplicity")
    charge, multiplicity = map(int, lines[i].split())
    i += 1
    atoms = []
    while i < len(lines) and lines[i].strip():
        fields = lines[i].split()
        if len(fields) != 4 or not re.fullmatch(r"[A-Z][a-z]?", fields[0]):
            raise ValueError("Only element-symbol Cartesian Gaussian coordinates are supported")
        xyz = [float(value.replace("D", "E").replace("d", "e")) for value in fields[1:]]
        if not all(math.isfinite(value) for value in xyz):
            raise ValueError("Coordinates must be finite")
        atoms.append((fields[0], xyz))
        i += 1
    if not atoms:
        raise ValueError("No Gaussian Cartesian atoms found")
    block = f"{len(atoms)}\n{' '.join(title)}\n" + "".join(
        f"{symbol} {xyz[0]} {xyz[1]} {xyz[2]}\n" for symbol, xyz in atoms)
    mol = Chem.MolFromXYZBlock(block)
    if mol is None:
        raise ValueError("Invalid Gaussian Cartesian atom block")
    mol.SetProp("_Name", " ".join(title) or path.stem)
    mol.SetIntProp("_InputCharge", charge)
    mol.SetIntProp("_InputMultiplicity", multiplicity)
    return [(mol, False)]


def xyz_records(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    result, i = [], 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        count = int(lines[i].strip())
        if count <= 0 or i + count + 2 > len(lines):
            raise ValueError("Incomplete or empty XYZ record")
        mol = Chem.MolFromXYZBlock("\n".join(lines[i:i + count + 2]) + "\n")
        if mol is None:
            raise ValueError("Invalid XYZ record")
        if not all(math.isfinite(v) for row in mol.GetConformer().GetPositions() for v in row):
            raise ValueError("Coordinates must be finite")
        mol.SetProp("_Name", lines[i + 1].strip() or path.stem)
        result.append((mol, False))
        i += count + 2
    return result


def openbabel_records(path):
    executable = shutil.which("obabel")
    if executable is None:
        raise ValueError("This format/engine needs the Open Babel obabel executable on PATH")
    with tempfile.TemporaryDirectory(prefix="chemical-convert-") as directory:
        intermediate = Path(directory) / "input.sdf"
        proc = subprocess.run([executable, str(path), "-O", str(intermediate)],
                              capture_output=True, text=True)
        if proc.returncode != 0 or not intermediate.exists():
            raise ValueError("Open Babel input conversion failed: " + proc.stderr.strip())
        return read_records(intermediate)


def read_records(path, use_openbabel=False):
    fmt = canonical_format(path.suffix)
    if use_openbabel or fmt not in DIRECT_INPUT:
        return openbabel_records(path)
    if fmt == "gjf":
        return gaussian_records(path)
    if fmt == "xyz":
        return xyz_records(path)
    if fmt == "sdf":
        mols = list(Chem.SDMolSupplier(str(path), removeHs=False))
    elif fmt == "smi":
        mols = []
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            fields = line.split(maxsplit=1)
            mol = Chem.MolFromSmiles(fields[0])
            if mol is None:
                raise ValueError(f"Invalid SMILES on line {line_no}")
            mol.SetProp("_Name", fields[1] if len(fields) > 1 else f"{path.stem}_{line_no}")
            mols.append(mol)
    else:
        reader = {"mol": Chem.MolFromMolFile, "pdb": Chem.MolFromPDBFile,
                  "mol2": Chem.MolFromMol2File}[fmt]
        mols = [reader(str(path), removeHs=False)]
    if not mols or any(mol is None for mol in mols):
        raise ValueError("Empty input or an unreadable molecular record")
    return [(mol, True) for mol in mols]


def ensure_graph(mol, known, charge):
    if known:
        return mol
    mol = Chem.Mol(mol)
    total_charge = charge if charge is not None else (mol.GetIntProp("_InputCharge") if mol.HasProp("_InputCharge") else 0)
    try:
        rdDetermineBonds.DetermineBonds(mol, charge=total_charge)
        Chem.SanitizeMol(mol)
    except Exception as exc:
        raise ValueError("Cannot determine a valid molecular graph from coordinates; supply a bond-bearing input or the correct --charge") from exc
    return mol


def ensure_coordinates(mol, three_dimensional=False):
    mol = Chem.Mol(mol)
    if mol.GetNumConformers() and (not three_dimensional or mol.GetConformer().Is3D()):
        return mol
    mol.RemoveAllConformers()
    if three_dimensional:
        mol = Chem.AddHs(mol)
        params = AllChem.ETKDGv3()
        params.randomSeed = 42
        if AllChem.EmbedMolecule(mol, params) != 0:
            raise ValueError("Could not generate 3D coordinates")
    else:
        AllChem.Compute2DCoords(mol)
    return mol


def write_records(records, output, fmt, args):
    if not records:
        raise ValueError("No input records")
    fmt = canonical_format(fmt)
    if len(records) > 1 and fmt in {"mol", "gjf", "pdb", "mol2", "cml", "mop", "zmt"}:
        raise ValueError(f"{fmt} output accepts one molecule; use SDF/SMI/XYZ for multiple records")
    output.parent.mkdir(parents=True, exist_ok=True)
    if fmt not in DIRECT_OUTPUT:
        executable = shutil.which("obabel")
        if executable is None:
            raise ValueError(f"{fmt} output needs Open Babel (obabel on PATH)")
        with tempfile.TemporaryDirectory(prefix="chemical-convert-") as directory:
            intermediate = Path(directory) / "input.sdf"
            write_records(records, intermediate, "sdf", args)
            proc = subprocess.run([executable, str(intermediate), "-O", str(output), "-o" + fmt],
                                  capture_output=True, text=True)
            if proc.returncode != 0 or not output.exists():
                raise ValueError("Open Babel output conversion failed: " + proc.stderr.strip())
        return
    prepared = []
    for mol, known in records:
        if fmt in {"mol", "sdf", "smi"}:
            mol = ensure_graph(mol, known, args.charge)
        if known and fmt in {"xyz", "gjf", "pdb"}:
            mol = Chem.AddHs(mol, addCoords=True)
        if fmt != "smi":
            mol = ensure_coordinates(mol, three_dimensional=fmt in {"xyz", "gjf", "pdb"})
        prepared.append(mol)
    if fmt == "sdf":
        writer = Chem.SDWriter(str(output))
        try:
            for mol in prepared:
                if mol.GetNumAtoms() > 999:
                    writer.SetForceV3000(True)
                writer.write(mol)
        finally:
            writer.close()
    elif fmt == "mol":
        Chem.MolToMolFile(prepared[0], str(output), forceV3000=prepared[0].GetNumAtoms() > 999)
    elif fmt == "smi":
        output.write_text("".join(Chem.MolToSmiles(mol) + " " + (mol.GetProp("_Name") if mol.HasProp("_Name") else "") + "\n" for mol in prepared), encoding="utf-8")
    elif fmt == "xyz":
        output.write_text("".join(Chem.MolToXYZBlock(mol) for mol in prepared), encoding="utf-8")
    elif fmt == "pdb":
        output.write_text("".join(Chem.MolToPDBBlock(mol) for mol in prepared), encoding="utf-8")
    else:
        mol = prepared[0]
        charge = args.charge if args.charge is not None else (mol.GetIntProp("_InputCharge") if mol.HasProp("_InputCharge") else Chem.GetFormalCharge(mol))
        multiplicity = args.multiplicity if args.multiplicity is not None else (mol.GetIntProp("_InputMultiplicity") if mol.HasProp("_InputMultiplicity") else 1 + sum(a.GetNumRadicalElectrons() for a in mol.GetAtoms()))
        if (sum(a.GetAtomicNum() for a in mol.GetAtoms()) - charge - (multiplicity - 1)) % 2:
            raise ValueError("Charge and multiplicity have incompatible electron parity")
        title = (mol.GetProp("_Name").strip() if mol.HasProp("_Name") else "") or output.stem
        link0 = ["%" + item.strip().lstrip("%") for item in args.link0.split(",")] if args.link0 else [f"%chk={output.stem}.chk", "%mem=4GB", "%nprocshared=4"]
        xyz_lines = Chem.MolToXYZBlock(mol).splitlines()[2:]
        output.write_text("\n".join(link0 + [f"#p {args.method}/{args.basis} opt freq", "", title, "", f"{charge} {multiplicity}"] + xyz_lines + ["", ""]), encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="*", help="Input files or quoted glob patterns")
    parser.add_argument("--input", "-i", dest="input_opt")
    parser.add_argument("--output", "-o")
    parser.add_argument("--output-dir", "-d")
    parser.add_argument("--format", "-f")
    parser.add_argument("--method", "-m", default="B3LYP")
    parser.add_argument("--basis", "-b", default="6-31G*")
    parser.add_argument("--charge", type=int, default=None)
    parser.add_argument("--multiplicity", type=int, default=None)
    parser.add_argument("--link0")
    engine = parser.add_mutually_exclusive_group()
    engine.add_argument("--use-openbabel", action="store_true")
    engine.add_argument("--use-rdkit", action="store_true")
    args = parser.parse_args(argv)
    if args.multiplicity is not None and args.multiplicity < 1:
        parser.error("--multiplicity must be positive")
    inputs = args.inputs + ([args.input_opt] if args.input_opt else [])
    paths = list(dict.fromkeys(Path(p) for pattern in inputs for p in (glob.glob(pattern) if glob.has_magic(pattern) else [pattern])))
    if not paths or any(not path.is_file() for path in paths):
        parser.error("Provide existing input files")
    if len(paths) > 1 and (not args.output_dir or args.output):
        parser.error("Multiple inputs require --output-dir and no --output")
    failures = 0
    for path in paths:
        try:
            fmt = canonical_format(args.format or (Path(args.output).suffix if args.output else "xyz"))
            output = Path(args.output) if args.output else ((Path(args.output_dir) / (path.stem + "." + fmt)) if args.output_dir else path.with_name(path.stem + "_converted." + fmt))
            if output.resolve() in {p.resolve() for p in paths}:
                raise ValueError("Output would overwrite an input file")
            if args.use_rdkit and canonical_format(path.suffix) not in DIRECT_INPUT:
                raise ValueError("This input format requires Open Babel")
            records = read_records(path, args.use_openbabel)
            write_records(records, output, fmt, args)
            print(f"OK {path} -> {output} ({len(records)} record(s))")
        except (ValueError, OSError, RuntimeError) as exc:
            failures += 1
            print(f"ERROR {path}: {exc}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
