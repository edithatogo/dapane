"""Compatibility imports for the historical source layout.

The implementation ships in ``nwau_py.scoring.scorer`` so installed wheels do
not depend on a sibling source checkout.
"""

from nwau_py.scoring.scorer import (
    _load_resources,
    _model_vars,
    _rescale_to_points,
    score_readmission,
)

__all__ = [
    "_load_resources",
    "_model_vars",
    "_rescale_to_points",
    "score_readmission",
]
