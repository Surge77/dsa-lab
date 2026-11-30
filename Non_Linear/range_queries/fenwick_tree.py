class FenwickTree:
    """
    Prefix and range sums with point updates, in O(log n) each.

    Layout: a list `_tree` of n + 1 slots, 1-indexed (slot 0 is unused). With
    lowbit(i) = i & -i, the lowest set bit of i, slot i holds the sum of the
    lowbit(i) values ending at position i:

        _tree[i] == values[i - lowbit(i)] + ... + values[i - 1]    (values 0-indexed)

    The public methods take 0-indexed positions and shift by one internally.
    """

    def __init__(self, values):
        """
        Build the tree from `values` (any sequence of numbers) in O(n).

        The input is copied, so changing `values` later does not affect the tree.
        Use `FenwickTree([0] * n)` for n zeros. An empty sequence is allowed; every
        query on it raises.
        """
        self._n = len(values)
        self._tree = [0] * (self._n + 1)
        for i in range(self._n):
            self._tree[i + 1] = values[i]
        # Linear build: once slot i is complete, push its total into the one parent
        # whose block contains it. n calls to add() would cost O(n log n) instead.
        for i in range(1, self._n + 1):
            parent = i + (i & -i)
            if parent <= self._n:
                self._tree[parent] += self._tree[i]

    def __len__(self) -> int:
        """Return the number of values. O(1)."""
        return self._n

    def _check_index(self, index: int, name: str) -> None:
        """Raise IndexError unless 0 <= index < len(self)."""
        if index < 0 or index >= self._n:
            raise IndexError(f"{name} {index} out of range for {self._n} values")

    def add(self, index: int, delta) -> None:
        """
        Add `delta` to values[index]. O(log n).

        This takes a change, not a new value: to set values[index] = x, add
        x - range_sum(index, index).

        Raises IndexError if index is not in [0, len - 1].
        """
        self._check_index(index, "index")
        i = index + 1  # 1-indexed; i = 0 would loop forever because lowbit(0) == 0
        while i <= self._n:
            self._tree[i] += delta
            i += i & -i  # next slot whose block also covers this position

    def prefix_sum(self, index: int):
        """
        Return values[0] + ... + values[index], inclusive. O(log n).

        Raises IndexError if index is not in [0, len - 1].
        """
        self._check_index(index, "index")
        total = 0
        i = index + 1
        while i > 0:
            total += self._tree[i]
            i -= i & -i  # drop the block just added; what remains ends before it
        return total

    def range_sum(self, left: int, right: int):
        """
        Return values[left] + ... + values[right], both ends inclusive. O(log n).

        Computed as prefix_sum(right) - prefix_sum(left - 1), which is why this
        structure only works for operations that can be undone by subtraction.

        Raises IndexError if either end is outside [0, len - 1], and ValueError if
        left > right.
        """
        self._check_index(left, "left")
        self._check_index(right, "right")
        if left > right:
            raise ValueError(f"left ({left}) must not exceed right ({right})")
        total = self.prefix_sum(right)
        if left > 0:
            total -= self.prefix_sum(left - 1)
        return total

    def __repr__(self) -> str:
        return f"FenwickTree(n={self._n})"
