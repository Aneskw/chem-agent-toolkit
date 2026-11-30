
import sys as _skill_sys
from pathlib import Path as _SkillPath
_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '../../scripts/_vendor').resolve()))
import json
from pymatgen.core import Lattice, Structure

struct = Structure(Lattice.cubic(3.0), ["Li"], [[0, 0, 0]])
s_dict = struct.as_dict()
data = [
    {"structure": s_dict, "properties": {"formation_energy": -1.2}},
    {"structure": s_dict, "properties": {"formation_energy": -1.3}},
]
with open("example_training_data.json", "w") as f:
    json.dump(data, f)
