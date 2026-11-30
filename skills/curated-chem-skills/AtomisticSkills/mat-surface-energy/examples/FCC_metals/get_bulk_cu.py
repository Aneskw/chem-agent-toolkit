
import sys as _skill_sys
from pathlib import Path as _SkillPath
_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '../../scripts/_vendor').resolve()))
import ase.build
from pymatgen.io.ase import AseAtomsAdaptor

atoms = ase.build.bulk("Cu", "fcc", a=3.61)
structure = AseAtomsAdaptor.get_structure(atoms)
structure.to(filename="Cu_bulk.cif")
