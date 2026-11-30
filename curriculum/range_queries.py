"""Curriculum entries for range-query structures (segment tree, Fenwick tree, sparse table)."""

from curriculum.schema import Complexity, Topic

C = Complexity

RANGE_QUERY_TOPICS: list[Topic] = [
    # ------------------------------------------------------- segment tree
    Topic(
        slug="segment_tree",
        name="Segment tree",
        family="Structures / range queries",
        module="Non_Linear.range_queries.segment_tree",
        entry="SegmentTree",
        mental_model=(
            "A binary tree over index ranges. The root covers the whole array, each "
            "child covers one half of its parent's range, and every node stores the "
            "answer (sum or minimum) for its range. Any query range splits into at most "
            "two partial nodes per level, and a point update only changes the log n "
            "nodes on the path from its leaf to the root."
        ),
        invariant=(
            "tree[node] is the combined answer for values[lo..hi], the range node "
            "covers; node 1 covers [0, n - 1] and the children 2*node and 2*node + 1 "
            "cover [lo, mid] and [mid + 1, hi]."
        ),
        complexity=C("O(n) build", "O(log n) update", "O(log n) query", "O(n)"),
        use_when=(
            "Range queries mixed with point updates: range sum, min or max under edits, "
            "counting over a value range, any associative combine such as gcd or max."
        ),
        avoid_when=(
            "The array never changes (prefix sums or a sparse table are simpler), or you "
            "only need sums with point updates (a Fenwick tree is shorter and lighter)."
        ),
        pitfalls=[
            "2n slots suffice for the iterative bottom-up layout but overflow the "
            "recursive 1-indexed one when n is not a power of two (n = 6 needs slot "
            "13). Allocate 4n.",
            "After the recursive update reaches the leaf, every ancestor must be "
            "recombined on the way back up. Changing only the leaf leaves stale "
            "answers above it.",
            "Returning 0 for a child outside the query is right for sum and wrong for "
            "min. Either return the operation's identity (infinity for min) or only "
            "descend into children that overlap the query, as this file does.",
            "Mixing half-open and inclusive ranges between build, update and query "
            "gives off-by-one answers that still pass small examples. Use inclusive "
            "[left, right] everywhere.",
            "Adding x to a whole range needs lazy propagation. Looping point updates "
            "over the range costs O(k log n) for k indices.",
        ],
        see_also=["fenwick_tree", "sparse_table", "binary_tree", "min_heap"],
        interview=[
            "Range Sum Query - Mutable (LC 307)",
            "Count of Smaller Numbers After Self (LC 315)",
            "Falling Squares (LC 699)",
            "Longest Increasing Subsequence II (LC 2407)",
        ],
    ),
    # ------------------------------------------------------- fenwick tree
    Topic(
        slug="fenwick_tree",
        name="Fenwick tree (binary indexed tree)",
        family="Structures / range queries",
        module="Non_Linear.range_queries.fenwick_tree",
        entry="FenwickTree",
        mental_model=(
            "Prefix sums that survive updates. Slot i (1-indexed) stores the sum of the "
            "lowbit(i) values ending at position i, where lowbit(i) = i & -i is the "
            "lowest set bit. A prefix sum repeatedly strips the lowest bit, adding one "
            "slot per step; an update repeatedly adds it, touching every slot whose "
            "block covers the index. Both walks take at most log n steps."
        ),
        invariant=(
            "For every 1 <= i <= n, tree[i] == values[i - lowbit(i)] + ... + "
            "values[i - 1] (values 0-indexed), with lowbit(i) = i & -i; tree[0] is unused."
        ),
        complexity=C("O(n) build", "O(log n) add", "O(log n) prefix or range sum", "O(n)"),
        use_when=(
            "Prefix or range sums with point updates, counting inversions or smaller "
            "elements seen so far by indexing on value, frequency tables with rank queries."
        ),
        avoid_when=(
            "The operation cannot be undone by subtraction (min, max): range_sum is a "
            "difference of two prefixes, so use a segment tree or sparse table. On a "
            "static array plain prefix sums answer in O(1)."
        ),
        pitfalls=[
            "The tree is 1-indexed because lowbit(0) is 0: an update loop that starts "
            "at index 0 never advances. Shift by one at the public boundary.",
            "range_sum(l, r) is prefix(r) - prefix(l - 1). Writing prefix(r) - "
            "prefix(l) silently drops values[l].",
            "add() takes a delta, not a new value. To assign, read the current value "
            "with range_sum(i, i) and add the difference.",
            "Building with n calls to add() costs O(n log n). Pushing each slot once "
            "into its parent i + lowbit(i) builds in O(n).",
            "Counting by value (inversions, LC 315) needs coordinate compression first, "
            "or the tree is sized by the largest value instead of by n.",
        ],
        see_also=["segment_tree", "sparse_table", "my_array", "binary_search"],
        interview=[
            "Range Sum Query - Mutable (LC 307)",
            "Count of Smaller Numbers After Self (LC 315)",
            "Reverse Pairs (LC 493)",
            "Create Sorted Array through Instructions (LC 1649)",
            "Count of Range Sum (LC 327)",
        ],
    ),
    # ------------------------------------------------------- sparse table
    Topic(
        slug="sparse_table",
        name="Sparse table",
        family="Structures / range queries",
        module="Non_Linear.range_queries.sparse_table",
        entry="SparseTable",
        mental_model=(
            "Precompute the minimum of every block whose length is a power of two: "
            "table[k][i] covers values[i .. i + 2^k - 1] and is built from two blocks of "
            "level k - 1. Any range [l, r] is covered by two blocks of length 2^k, with "
            "k = floor(log2(r - l + 1)), one starting at l and one ending at r. They "
            "overlap, which is harmless for min because min(x, x) = x, so a query is two "
            "lookups."
        ),
        invariant=(
            "table[k][i] == min(values[i .. i + 2^k - 1]) for every level k with "
            "2^k <= n and every start 0 <= i <= n - 2^k."
        ),
        complexity=C(
            "O(n log n) build", "O(1) range min", "no updates (rebuild O(n log n))",
            "O(n log n)",
        ),
        use_when=(
            "Many range-minimum (or max, gcd, bitwise and/or) queries on an array that "
            "never changes: LCA through an Euler tour, LCP queries over a suffix array."
        ),
        avoid_when=(
            "The array changes (one update invalidates O(n) entries; use a segment tree), "
            "or the operation is not idempotent, like sum, where the overlapping blocks "
            "count shared elements twice (use prefix sums or a Fenwick tree)."
        ),
        pitfalls=[
            "The two query blocks overlap. That is correct only for idempotent "
            "operations; the same trick for sum double-counts the overlap.",
            "Level k has n - 2^k + 1 starts, not n. Sizing every row at n and reading "
            "past the valid starts mixes in placeholder values.",
            "The second query block starts at r - 2^k + 1. Starting it at r - 2^k "
            "reaches one value too far left and can miss values[r].",
            "Building level k combines the blocks at i and i + 2^(k-1). Using i + 1 or "
            "i + 2^k as the second half silently computes the wrong minimum.",
        ],
        see_also=["segment_tree", "fenwick_tree", "binary_tree_lca"],
        interview=[
            "Sliding Window Maximum (LC 239) - range max per window",
            "Kth Ancestor of a Tree Node (LC 1483) - the same doubling table",
            "Number of Subarrays With GCD Equal to K (LC 2447) - gcd is idempotent",
            "Minimum Cost Tree From Leaf Values (LC 1130)",
        ],
    ),
]
