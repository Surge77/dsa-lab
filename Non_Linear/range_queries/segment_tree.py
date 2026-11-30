SUM = "sum"
MIN = "min"
KINDS = (SUM, MIN)


class SegmentTree:
    """
    Inclusive range queries (sum or minimum) with point updates, in O(log n) each.

    Layout: a list `_tree` of 4n slots, 1-indexed. Node 1 is the root and covers
    [0, n - 1]. A node covering [lo, hi] has children 2*node covering [lo, mid] and
    2*node + 1 covering [mid + 1, hi], where mid = (lo + hi) // 2. Leaves cover a
    single index. Slot 0 is unused.
    """

    def __init__(self, values, kind: str = SUM):
        """
        Build the tree from `values` (any sequence) in O(n) time and O(n) space.

        `kind` picks what `query` returns: "sum" for the sum of the range, "min" for
        its smallest value. The input is copied, so changing `values` later does not
        affect the tree. An empty sequence is allowed; every query on it raises.

        Raises ValueError if `kind` is not "sum" or "min".
        """
        if kind not in KINDS:
            raise ValueError(f"kind must be 'sum' or 'min', got {kind!r}")
        self._kind = kind
        self._n = len(values)
        # 4n is the safe bound for this recursive layout; 2n overflows when n is
        # not a power of two (n = 6 already needs slot 13).
        self._tree = [0] * (4 * self._n)
        if self._n > 0:
            self._build(1, 0, self._n - 1, values)

    def __len__(self) -> int:
        """Return the number of values the tree covers. O(1)."""
        return self._n

    def _combine(self, left, right):
        """Return the answer for two adjacent ranges given each one's answer. O(1)."""
        if self._kind == SUM:
            return left + right
        return left if left <= right else right

    def _build(self, node: int, lo: int, hi: int, values) -> None:
        """Fill `node`, which covers [lo, hi], and everything below it. O(hi - lo + 1)."""
        if lo == hi:
            self._tree[node] = values[lo]
            return
        mid = (lo + hi) // 2
        self._build(2 * node, lo, mid, values)
        self._build(2 * node + 1, mid + 1, hi, values)
        self._tree[node] = self._combine(self._tree[2 * node], self._tree[2 * node + 1])

    def _check_index(self, index: int, name: str) -> None:
        """Raise IndexError unless 0 <= index < len(self)."""
        if index < 0 or index >= self._n:
            raise IndexError(f"{name} {index} out of range for {self._n} values")

    def update(self, index: int, value) -> None:
        """
        Set values[index] = value and repair every node above it. O(log n).

        Raises IndexError if index is not in [0, len - 1].
        """
        self._check_index(index, "index")
        self._update(1, 0, self._n - 1, index, value)

    def _update(self, node: int, lo: int, hi: int, index: int, value) -> None:
        """Walk from `node` down to the leaf for `index`, then recombine on the way up."""
        if lo == hi:
            self._tree[node] = value
            return
        mid = (lo + hi) // 2
        if index <= mid:
            self._update(2 * node, lo, mid, index, value)
        else:
            self._update(2 * node + 1, mid + 1, hi, index, value)
        # Without this line the leaf changes but every ancestor keeps a stale answer.
        self._tree[node] = self._combine(self._tree[2 * node], self._tree[2 * node + 1])

    def query(self, left: int, right: int):
        """
        Return the sum (or minimum) of values[left..right], both ends inclusive.

        O(log n): the range splits into at most two partial nodes per level.

        Raises IndexError if either end is outside [0, len - 1], and ValueError if
        left > right.
        """
        self._check_index(left, "left")
        self._check_index(right, "right")
        if left > right:
            raise ValueError(f"left ({left}) must not exceed right ({right})")
        return self._query(1, 0, self._n - 1, left, right)

    def _query(self, node: int, lo: int, hi: int, left: int, right: int):
        """
        Answer for [left, right], which lies inside `node`'s range [lo, hi].

        Only children that overlap the query are visited, so no identity value
        (0 for sum, infinity for min) is ever needed.
        """
        if left <= lo and hi <= right:
            return self._tree[node]
        mid = (lo + hi) // 2
        if right <= mid:
            return self._query(2 * node, lo, mid, left, right)
        if left > mid:
            return self._query(2 * node + 1, mid + 1, hi, left, right)
        left_answer = self._query(2 * node, lo, mid, left, right)
        right_answer = self._query(2 * node + 1, mid + 1, hi, left, right)
        return self._combine(left_answer, right_answer)

    def __repr__(self) -> str:
        return f"SegmentTree(n={self._n}, kind={self._kind!r})"
