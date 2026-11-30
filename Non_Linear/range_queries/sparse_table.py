class SparseTable:
    """
    Range minimum queries on an array that never changes: O(n log n) build, O(1) query.

    Layout: `_table[k][i]` is the minimum of the 2**k values starting at i, so row k
    has n - 2**k + 1 entries. `_log[length]` is floor(log2(length)), precomputed so a
    query does no logarithm arithmetic.
    """

    def __init__(self, values):
        """
        Build the table from `values` (any sequence of mutually comparable items).

        O(n log n) time and space. The input is copied, so changing `values` later
        does not affect the table. An empty sequence is allowed; every query on it
        raises.
        """
        self._n = len(values)

        self._log = [0] * (self._n + 1)
        for length in range(2, self._n + 1):
            self._log[length] = self._log[length // 2] + 1

        self._table = []
        if self._n == 0:
            return

        row = [0] * self._n
        for i in range(self._n):
            row[i] = values[i]
        self._table.append(row)  # level 0: blocks of length 1

        k = 1
        while (1 << k) <= self._n:
            previous = self._table[k - 1]
            half = 1 << (k - 1)
            row = [0] * (self._n - (1 << k) + 1)
            for i in range(len(row)):
                # A block of length 2**k is two blocks of length 2**(k-1): one at i,
                # one starting half-way along at i + half.
                row[i] = min(previous[i], previous[i + half])
            self._table.append(row)
            k += 1

    def __len__(self) -> int:
        """Return the number of values. O(1)."""
        return self._n

    def _check_index(self, index: int, name: str) -> None:
        """Raise IndexError unless 0 <= index < len(self)."""
        if index < 0 or index >= self._n:
            raise IndexError(f"{name} {index} out of range for {self._n} values")

    def query(self, left: int, right: int):
        """
        Return the minimum of values[left..right], both ends inclusive. O(1).

        Two blocks of length 2**k, k = floor(log2(right - left + 1)), cover the
        range: one starts at left, the other ends at right. They may overlap, which
        is harmless for min because min(x, x) == x.

        Raises IndexError if either end is outside [0, len - 1], and ValueError if
        left > right.
        """
        self._check_index(left, "left")
        self._check_index(right, "right")
        if left > right:
            raise ValueError(f"left ({left}) must not exceed right ({right})")
        k = self._log[right - left + 1]
        from_left = self._table[k][left]
        from_right = self._table[k][right - (1 << k) + 1]
        return min(from_left, from_right)

    def __repr__(self) -> str:
        return f"SparseTable(n={self._n})"
