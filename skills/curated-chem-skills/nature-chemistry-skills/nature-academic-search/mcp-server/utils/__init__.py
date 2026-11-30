"""Utility modules for academic search."""

import sys as _skill_sys
from pathlib import Path as _SkillPath
_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '../../scripts/_vendor').resolve()))

from .config import Config, get_config
from .errors import AcademicSearchError, ConfigError, DataSourceError, TimeoutError
from .logging import setup_logging

__all__ = [
    "AcademicSearchError",
    "DataSourceError",
    "TimeoutError",
    "ConfigError",
    "setup_logging",
    "get_config",
    "Config",
]
