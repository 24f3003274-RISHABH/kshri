import math
import statistics
from .core import Array, DataFrame

def bar_chart(labels, values, width=25):
    """Render a clean instant bar chart right in the terminal or Colab."""
    vals = list(values.data if isinstance(values, Array) else values)
    lbls = list(labels.data if isinstance(labels, Array) else labels)
    if not vals:
        return "No data to plot."
    max_val = max(vals) or 1
    lines = []
    for label, val in zip(lbls, vals):
        bar_len = int((val / max_val) * width)
        bar = "█" * bar_len
        lines.append(f"{str(label):<12} | {bar} {val}")
    chart = "\n".join(lines)
    print(chart)
    return chart

def quick_predict(x_vals, y_vals, predict_for):
    """1-line Linear Regression: trains on (x, y) and predicts a new value."""
    x = list(x_vals.data if isinstance(x_vals, Array) else x_vals)
    y = list(y_vals.data if isinstance(y_vals, Array) else y_vals)
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Need at least 2 matching data points to train!")

    mean_x, mean_y = statistics.mean(x), statistics.mean(y)
    numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
    denominator = sum((xi - mean_x) ** 2 for xi in x) or 1e-9

    slope = numerator / denominator
    intercept = mean_y - slope * mean_x
    prediction = slope * predict_for + intercept
    return round(prediction, 4)

def cosine_similarity(vec1, vec2):
    """Compute AI embedding similarity (-1 to 1) for RAG and semantic search."""
    v1 = list(vec1.data if isinstance(vec1, Array) else vec1)
    v2 = list(vec2.data if isinstance(vec2, Array) else vec2)
    dot = sum(a * b for a, b in zip(v1, v2))
    mag1 = math.sqrt(sum(a * a for a in v1))
    mag2 = math.sqrt(sum(b * b for b in v2))
    if mag1 == 0 or mag2 == 0:
        return 0.0
    return round(dot / (mag1 * mag2), 4)

def to_llm_prompt(df, question="Summarize key insights from this data:"):
    """Convert a DataFrame into a clean, token-efficient Markdown table for LLMs."""
    cols = df.columns if isinstance(df, DataFrame) else df
    headers = list(cols.keys())
    rows = zip(*cols.values())
    table = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        table.append("| " + " | ".join(str(x) for x in row) + " |")
    return f"{question}\n\n" + "\n".join(table)
