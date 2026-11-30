"""Curriculum entries for interview techniques built on the core structures."""

from curriculum.schema import Complexity, Topic

C = Complexity

TECHNIQUE_TOPICS: list[Topic] = [
    Topic(
        slug="monotonic_stack",
        name="Monotonic stack",
        family="Structures / linear",
        module="Linear.monotonic_stack",
        entry="next_greater",
        mental_model=(
            "A stack of items still waiting for an answer, kept in decreasing order. "
            "Each new item answers every waiting item it beats, then waits itself, so "
            "every item is pushed once and popped once."
        ),
        invariant="Values at the stacked indices decrease from bottom to top.",
        complexity=C("O(n)", "O(n)", "O(n)", "O(n)"),
        use_when=(
            "Next or previous greater/smaller element, spans, largest rectangle, "
            "trapping rain water, sum of subarray minimums."
        ),
        avoid_when="The question is about a fixed-size window (use a monotonic deque).",
        pitfalls=[
            "Store indices, not values: the answer usually needs positions or widths.",
            "Strict versus non-strict comparison decides how equal values are counted; "
            "contribution problems need < on one side and <= on the other.",
            "Items left on the stack at the end have no answer; handle them or flush "
            "with a sentinel.",
        ],
        see_also=["stack", "monotonic_deque"],
        interview=[
            "Daily Temperatures (LC 739)",
            "Next Greater Element II (LC 503)",
            "Largest Rectangle in Histogram (LC 84)",
            "Sum of Subarray Minimums (LC 907)",
        ],
    ),
    Topic(
        slug="monotonic_deque",
        name="Monotonic deque",
        family="Structures / linear",
        module="Linear.monotonic_deque",
        entry="sliding_window_max",
        mental_model=(
            "A window's maximum can only be an element with nothing larger after it in "
            "the window. Keep just those candidates, in decreasing order, in a deque: "
            "new values evict smaller ones from the back, old ones expire from the front."
        ),
        invariant="Deque indices are inside the window and their values decrease front to back.",
        complexity=C("O(n)", "O(n)", "O(n)", "O(k)"),
        use_when=(
            "Sliding window max or min, DP transitions over a sliding range "
            "(constrained subsequence sum, jump game VI), shortest subarray with sum >= k."
        ),
        avoid_when="The window is the whole prefix (a running max is enough).",
        pitfalls=[
            "Expire the front by index (front <= i - k), not by value.",
            "Pop smaller-or-equal from the back, or duplicates pile up and the deque is "
            "no longer strictly decreasing (still correct, but slower to reason about).",
            "Results start only once the first full window is reached (i >= k - 1).",
        ],
        see_also=["deque", "monotonic_stack"],
        interview=[
            "Sliding Window Maximum (LC 239)",
            "Shortest Subarray with Sum at Least K (LC 862)",
            "Constrained Subsequence Sum (LC 1425)",
            "Jump Game VI (LC 1696)",
        ],
    ),
    Topic(
        slug="lazy_segment_tree",
        name="Segment tree with lazy propagation",
        family="Structures / range queries",
        module="Non_Linear.range_queries.lazy_segment_tree",
        entry="LazySegmentTree",
        mental_model=(
            "A range update stops at the O(log n) nodes that exactly cover the range and "
            "leaves an IOU there. Only when a later operation needs to look inside such "
            "a node is the IOU pushed one level down."
        ),
        invariant=(
            "sum[node] already includes every add applied at or above node; pending[node] "
            "is owed to its children only."
        ),
        complexity=C("O(n) build", "O(log n) range add", "O(log n) range sum", "O(n)"),
        use_when=(
            "Range updates mixed with range queries: add to a range then sum it, "
            "range assign, counting booked intervals."
        ),
        avoid_when=(
            "Only point updates (plain segment tree or Fenwick), or only range adds with "
            "point reads (a difference array or Fenwick tree)."
        ),
        pitfalls=[
            "Push before descending in both update and query; forgetting it in query "
            "reads stale children.",
            "A pending add contributes delta * (segment length) to a sum node, not delta.",
            "Range assign and range add compose differently: an assign must clear any "
            "pending add below it.",
        ],
        see_also=["segment_tree", "fenwick_tree"],
        interview=[
            "Range Sum Query - Mutable (LC 307)",
            "My Calendar III (LC 732)",
            "Handling Sum Queries After Update (LC 2569)",
        ],
    ),
    Topic(
        slug="binary_lifting",
        name="Binary lifting (LCA)",
        family="Structures / trees",
        module="Non_Linear.trees.binary_lifting",
        entry="BinaryLifting",
        mental_model=(
            "Precompute each vertex's 1st, 2nd, 4th, 8th... ancestor. Any jump is a sum "
            "of powers of two, so it takes log n hops. For LCA, level the two vertices, "
            "then jump both by the largest steps that keep them apart."
        ),
        invariant="up[j][v] is v's 2^j-th ancestor, with the root as its own ancestor.",
        complexity=C("O(n log n) build", "O(log n) query", "O(log n) query", "O(n log n)"),
        use_when=(
            "Many LCA, k-th ancestor or tree-distance queries; also any 'jump k steps' "
            "on a functional graph."
        ),
        avoid_when="A single LCA query (one DFS is enough), or the tree changes.",
        pitfalls=[
            "Equalise depths before lifting both vertices together.",
            "Lift while the ancestors differ, then return the parent; lifting while they "
            "are equal overshoots past the LCA.",
            "Build depths and parents iteratively: a recursive DFS on a 10^5 path overflows.",
        ],
        see_also=["binary_tree_lca", "bst"],
        interview=[
            "Kth Ancestor of a Tree Node (LC 1483)",
            "Lowest Common Ancestor of a Binary Tree (LC 236)",
            "Minimum Edge Weight Equilibrium Queries in a Tree (LC 2846)",
        ],
    ),
    Topic(
        slug="zero_one_bfs",
        name="0-1 BFS",
        family="Structures / graphs",
        module="Non_Linear.graphs.zero_one_bfs",
        entry="zero_one_bfs",
        mental_model=(
            "Dijkstra where the priority queue is a deque: a free (0) edge keeps the "
            "distance, so its vertex jumps the queue to the front; a paid (1) edge goes "
            "to the back. The deque stays sorted by distance without a heap."
        ),
        invariant="Distances in the deque never decrease from front to back and span at most two values.",
        complexity=C("O(V + E)", "O(V + E)", "O(V + E)", "O(V + E)"),
        use_when=(
            "Shortest paths where moves are free or cost one: minimum obstacles to "
            "remove, minimum arrow changes in a grid, minimum edge reversals."
        ),
        avoid_when="Weights take other values (Dijkstra), or all weights are equal (plain BFS).",
        pitfalls=[
            "A vertex can enter the deque twice; relax only on a strict improvement.",
            "Push 0-edges to the front and 1-edges to the back, never the reverse.",
            "Edge reversal tricks: add each edge forward with cost 0 and backward with cost 1.",
        ],
        see_also=["directed_weighted_graph", "undirected_graph"],
        interview=[
            "Minimum Obstacle Removal to Reach Corner (LC 2290)",
            "Minimum Cost to Make at Least One Valid Path in a Grid (LC 1368)",
            "Reorder Routes to Make All Paths Lead to the City Zero (LC 1466)",
        ],
    ),
]
