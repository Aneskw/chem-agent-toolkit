"""Unified error types for academic search operations."""

import sys as _skill_sys
from pathlib import Path as _SkillPath
_skill_sys.path.insert(0, str((_SkillPath(__file__).resolve().parent / '../../scripts/_vendor').resolve()))


class AcademicSearchError(Exception):
    """Base exception for academic search operations."""


class DataSourceError(AcademicSearchError):
    """Error from a specific data source."""

    def __init__(self, source: str, message: str, original_error: Exception | None = None):
        self.source = source
        self.original_error = original_error
        super().__init__(f"[{source}] {message}")


class TimeoutError(AcademicSearchError):
    """Request timeout after retries."""


class ConfigError(AcademicSearchError):
    """Configuration error."""
