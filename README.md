# Kshri

[![PyPI version](https://fury.io)](https://pypi.org)
[![License: MIT](https://shields.io)](https://opensource.org)

**Kshri** is a lightweight Python array and DataFrame library built with personality, human-readable insights, and Indian number formatting.

## Installation
```bash
pip install kshri
```

## Project Structure
```text
kshri-project/
├── pyproject.toml          # Build configuration & PyPI metadata
├── README.md               # Main documentation
├── LICENSE                 # MIT Open-Source License
└── src/
    └── kshri/
        ├── __init__.py     # Public exports (Array, DataFrame, all functions)
        ├── core.py         # Core Array and DataFrame classes
        └── crazy.py        # Data inspection, time_travel, and formatting tools
```

## Functions & Usage

### 1. `roast(df)`
Scans a `DataFrame` or dictionary for missing values and tiny datasets, returning a brutally honest summary.
```python
from kshri import DataFrame, roast

df = DataFrame({"name": ["Rishabh", "Aman"], "score": [95, None]})
print(roast(df))
```

### 2. `time_travel(df, steps=1)`
Reverts changes (`drop`, column edits) made to a `kshri.DataFrame`.
```python
from kshri import DataFrame, time_travel

df = DataFrame({"a":, "b": [3, 4]})
df.drop("b")
time_travel(df)  # Restores column "b"
```

### 3. `vibe_check(df)`
Detects mixed data types or numbers accidentally stored as strings inside columns.
```python
from kshri import DataFrame, vibe_check

df = DataFrame({"age": ["21", "25"]})
print(vibe_check(df))
```

### 4. `indian_format(num_or_arr)`
Formats numbers or `Array` items using the Indian numbering system (Lakhs and Crores).
```python
from kshri import indian_format

print(indian_format(12500000))  # "1,25,00,000"
```

### 5. `explain_like_im_5(arr)`
Summarizes median, mean, range, and extreme outliers in plain English.
```python
from kshri import Array, explain_like_im_5

print(explain_like_im_5(Array([10, 12, 11, 500])))
```

### 6. `chaotic_sort(arr, chaos=True, chaos_rate=0.2)`
Sorts an array while optionally swapping a small percentage of elements for stress-testing pipelines.
```python
from kshri import chaotic_sort

print(chaotic_sort([5, 1, 4, 2, 3]))
```
