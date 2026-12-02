# Kshri

[![PyPI version](https://fury.io)](https://pypi.org)
[![License: MIT](https://shields.io)](https://opensource.org)

**Kshri** is an all-in-one lightweight Python library for **DataFrames, One-Line EDA Dashboards, Machine Learning, AI Embeddings, and Indian Number Formatting**—with zero external dependencies.

## Installation
```bash
pip install kshri
```

## Quickstart: One-Line EDA Dashboard
```python
from kshri import DataFrame, dashboard

df = DataFrame({
    "city": ["Delhi", "Mumbai", "Bengaluru", "Pune"],
    "revenue": [1200000, 2500000, None, 980000]
})
dashboard(df)
```

## All Features & Functions

### Data & EDA
* **`DataFrame.read_csv(filepath)`**: Loads CSV files with automatic number parsing.
* **`df.auto_clean()`**: Automatically fills missing numbers with the median and missing text with `"Unknown"`.
* **`dashboard(df)`**: Generates a dark-mode interactive HTML dashboard (auto-renders inside Google Colab & Jupyter).
* **`roast(df)`**: Scans messy data and gives a brutally honest, funny data-quality report.
* **`vibe_check(df)`**: Catches mixed column data types or numbers hiding as strings.
* **`time_travel(df, steps=1)`**: Undo button for DataFrames—reverts column drops and edits.

### Math, Charts, ML & AI
* **`Array` Math**: Supports `+`, `*`, `.sum()`, `.mean()`, and `.std()`.
* **`bar_chart(labels, values)`**: Instant terminal and Colab Unicode bar charts.
* **`quick_predict(x, y, predict_for)`**: 1-line Linear Regression training and prediction.
* **`cosine_similarity(vec1, vec2)`**: Vector similarity scoring for AI embeddings and RAG pipelines.
* **`to_llm_prompt(df)`**: Converts a DataFrame into a clean Markdown table ready for LLM prompts.
* **`indian_format(num_or_arr)`**: Formats numbers using the Indian numbering system (Lakhs & Crores).
* **`explain_like_im_5(arr)`**: Explains averages, medians, and outliers in plain English.
* **`chaotic_sort(arr)`**: Stress-tests data pipelines with controlled random swaps.
