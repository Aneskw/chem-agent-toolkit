"""Run the package-local AtomisticSkills tool backend."""

import sys as _skill_sys
from pathlib import Path as _SkillPath
_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '_vendor').resolve()))
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / "_vendor"))
from src.mcp_server.cli import main
if __name__ == "__main__":
    raise SystemExit(main())
