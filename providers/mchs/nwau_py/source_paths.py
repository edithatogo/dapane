"""Locate externally supplied calculator source packs without network access."""

from __future__ import annotations

import os
from pathlib import Path

SOURCE_ROOT_ENV = "NWAU_SOURCE_ROOT"


def source_root(*, default: str | Path = ".") -> Path:
    """Return the explicit source root, or preserve the caller's legacy default.

    The root contains ``archive/sas`` and ``excel_calculator/data``. An explicit
    but invalid setting must never fall back to another source pack. Callers
    retain responsibility for source rights, editions and source validation.
    """
    configured = os.environ.get(SOURCE_ROOT_ENV)
    if configured is None:
        return Path(default)
    if not configured.strip():
        raise ValueError(f"{SOURCE_ROOT_ENV} must name an existing directory")
    root = Path(configured).expanduser().resolve()
    if not root.is_dir():
        raise FileNotFoundError(
            f"{SOURCE_ROOT_ENV} is not an existing directory: {root}"
        )
    return root
