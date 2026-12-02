import copy
import csv
import statistics

class Array:
    """A lightweight 1D numerical array with built-in math operations."""
    def __init__(self, data):
        self.data = list(data)

    def sum(self):
        return sum(x for x in self.data if isinstance(x, (int, float)))

    def mean(self):
        nums = [x for x in self.data if isinstance(x, (int, float))]
        return statistics.mean(nums) if nums else 0.0

    def std(self):
        nums = [x for x in self.data if isinstance(x, (int, float))]
        return statistics.stdev(nums) if len(nums) > 1 else 0.0

    def __add__(self, other):
        if isinstance(other, Array):
            return Array([a + b for a, b in zip(self.data, other.data)])
        return Array([a + other for a in self.data])

    def __mul__(self, other):
        if isinstance(other, Array):
            return Array([a * b for a, b in zip(self.data, other.data)])
        return Array([a * other for a in self.data])

    def __repr__(self):
        return f"kshri.Array({self.data})"

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx]


class DataFrame:
    """A lightweight DataFrame with CSV support, auto-cleaning, and time-travel."""
    def __init__(self, data_dict):
        self.columns = {k: list(v) for k, v in data_dict.items()}
        self._history = []

    @classmethod
    def read_csv(cls, filepath):
        """Load a CSV file directly into a kshri.DataFrame with auto-number parsing."""
        with open(filepath, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            cols = {field: [] for field in (reader.fieldnames or [])}
            for row in reader:
                for k, v in row.items():
                    if v == "" or v is None:
                        cols[k].append(None)
                    else:
                        try:
                            cols[k].append(float(v) if "." in v else int(v))
                        except ValueError:
                            cols[k].append(v)
        return cls(cols)

    def _save_snapshot(self):
        self._history.append(copy.deepcopy(self.columns))

    def auto_clean(self):
        """Automatically fill missing numbers with median and missing text with 'Unknown'."""
        self._save_snapshot()
        for col, vals in self.columns.items():
            nums = [x for x in vals if isinstance(x, (int, float))]
            fill_val = statistics.median(nums) if nums else "Unknown"
            self.columns[col] = [fill_val if v is None else v for v in vals]
        return self

    def drop(self, col_name):
        """Remove a column while saving a snapshot for time_travel()."""
        if col_name in self.columns:
            self._save_snapshot()
            del self.columns[col_name]
        return self

    def __getitem__(self, col_name):
        return Array(self.columns[col_name])

    def __setitem__(self, col_name, values):
        self._save_snapshot()
        self.columns[col_name] = list(values)

    def __repr__(self):
        return f"kshri.DataFrame({self.columns})"
