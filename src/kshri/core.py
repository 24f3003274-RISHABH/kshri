import copy

class Array:
    """A lightweight 1D array container for Kshri."""
    def __init__(self, data):
        self.data = list(data)

    def __repr__(self):
        return f"kshri.Array({self.data})"

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx]


class DataFrame:
    """A lightweight tabular DataFrame with built-in time-travel history."""
    def __init__(self, data_dict):
        self.columns = {k: list(v) for k, v in data_dict.items()}
        self._history = []

    def _save_snapshot(self):
        self._history.append(copy.deepcopy(self.columns))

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
