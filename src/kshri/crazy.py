import random
import statistics
from .core import Array, DataFrame

def roast(df):
    cols = df.columns if isinstance(df, DataFrame) else df
    if not cols:
        return "Empty dataset? Bold strategy."
    
    total_rows = len(next(iter(cols.values())))
    missing = sum(1 for col in cols.values() for val in col if val is None)
    
    report = [f"Dataset size: {total_rows} rows."]
    if missing > 0:
        report.append(f"Bro, you have {missing} missing values. Did your cat walk on the keyboard?")
    elif total_rows < 5:
        report.append(f"{total_rows} rows? That's not Big Data, that's a sticky note.")
    else:
        report.append("Actually clean data. Did you fake this dataset?")
    return "\n".join(report)

def vibe_check(df):
    cols = df.columns if isinstance(df, DataFrame) else df
    warnings = []
    for name, values in cols.items():
        types = {type(v).__name__ for v in values if v is not None}
        if len(types) > 1:
            warnings.append(f"Column '{name}' has mixed vibes (types: {types}).")
        elif "str" in types and any(str(v).isdigit() for v in values if v is not None):
            warnings.append(f"Column '{name}' has numbers hiding as strings!")
    return "\n".join(warnings) if warnings else "Vibe check passed! All columns look consistent."

def chaotic_sort(arr, chaos=True, chaos_rate=0.2):
    data = list(arr.data if isinstance(arr, Array) else arr)
    sorted_data = sorted(data)
    if chaos and len(sorted_data) > 1:
        swaps = max(1, int(len(sorted_data) * chaos_rate))
        for _ in range(swaps):
            i, j = random.sample(range(len(sorted_data)), 2)
            sorted_data[i], sorted_data[j] = sorted_data[j], sorted_data[i]
    return Array(sorted_data)

def time_travel(df, steps=1):
    if not isinstance(df, DataFrame):
        raise TypeError("time_travel requires a kshri.DataFrame!")
    for _ in range(steps):
        if df._history:
            df.columns = df._history.pop()
        else:
            print("Cannot travel further back—you are at the beginning of time!")
            break
    return df

def explain_like_im_5(arr):
    data = [x for x in (arr.data if isinstance(arr, Array) else arr) if isinstance(x, (int, float))]
    if not data:
        return "There are no numbers here for me to explain!"
    avg = statistics.mean(data)
    med = statistics.median(data)
    high = max(data)
    low = min(data)
    
    msg = f"Most numbers sit around {med:.1f} (average is {avg:.1f}). The smallest is {low} and the biggest is {high}."
    if high > med * 3 and med > 0:
        msg += f" Watch out: that massive spike at {high} is pulling your average way up!"
    return msg

def indian_format(num_or_arr):
    def _format_one(n):
        s, *dec = f"{n}".split(".")
        neg = s.startswith("-")
        if neg:
            s = s[1:]
        if len(s) > 3:
            last3 = s[-3:]
            rest = s[:-3]
            pairs = []
            while len(rest) > 2:
                pairs.append(rest[-2:])
                rest = rest[:-2]
            if rest:
                pairs.append(rest)
            s = ",".join(reversed(pairs)) + "," + last3
        return ("-" if neg else "") + s + ("." + dec[0] if dec else "")

    if isinstance(num_or_arr, (Array, list)):
        data = num_or_arr.data if isinstance(num_or_arr, Array) else num_or_arr
        return [_format_one(x) for x in data]
    return _format_one(num_or_arr)
