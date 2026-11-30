"""Shared, validated Wannier90 file readers and Hamiltonian interpolation."""

import sys as _skill_sys
from pathlib import Path as _SkillPath
_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '../_vendor').resolve()))
