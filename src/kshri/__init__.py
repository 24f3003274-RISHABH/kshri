from .core import Array, DataFrame
from .crazy import (
    roast,
    vibe_check,
    chaotic_sort,
    time_travel,
    explain_like_im_5,
    indian_format,
)
from .modern import (
    bar_chart,
    quick_predict,
    cosine_similarity,
    to_llm_prompt,
)
from .eda import dashboard
from . import datasets

__version__ = "0.3.2"
__all__ = [
    "Array",
    "DataFrame",
    "roast",
    "vibe_check",
    "chaotic_sort",
    "time_travel",
    "explain_like_im_5",
    "indian_format",
    "bar_chart",
    "quick_predict",
    "cosine_similarity",
    "to_llm_prompt",
    "dashboard",
    "datasets",
]
