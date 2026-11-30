"""Curriculum entries for dynamic programming: knapsack, LIS, LCS/edit distance, interval and bitmask DP."""

from curriculum.schema import Complexity, Topic

C = Complexity

DP_TOPICS: list[Topic] = [
    Topic(
        slug="knapsack",
        name="0/1 and unbounded knapsack",
        family="Dynamic programming / knapsack",
        module="Dynamic_Programming.knapsack",
        entry="zero_one_knapsack",
        mental_model=(
            "best[c] is the most value that fits in capacity c. Each item either is or "
            "is not taken: best[c] = max(best[c], best[c - w] + v). The direction of the "
            "capacity sweep decides whether an item can be reused."
        ),
        invariant=(
            "After processing items 0..i, best[c] is the optimum over those items with "
            "total weight <= c."
        ),
        complexity=C("O(n * W)", "O(n * W)", "O(n * W)", "O(W)"),
        use_when=(
            "Choose a subset under one budget: subset sum, partition into equal halves, "
            "target sum with +/- signs, coin change (unbounded), last stone weight."
        ),
        avoid_when=(
            "The capacity is huge (10^9) but n is small: meet in the middle or DP over "
            "values instead of weights."
        ),
        pitfalls=[
            "0/1 needs the capacity loop to run downwards; upwards silently reuses an "
            "item and computes the unbounded answer.",
            "Counting ways and maximising value use the same table with different "
            "combines (+ versus max) and different base cases (best[0] = 1 for counting).",
            "Coin change counting combinations loops items outside, capacity inside; "
            "swapping the loops counts ordered sequences (permutations) instead.",
            "O(n * W) is pseudo-polynomial: fine for W = 10^5, hopeless for W = 10^9.",
        ],
        see_also=["longest_increasing_subsequence", "bitmask_tsp"],
        interview=[
            "Partition Equal Subset Sum (LC 416)",
            "Target Sum (LC 494)",
            "Coin Change (LC 322) and Coin Change II (LC 518)",
            "Last Stone Weight II (LC 1049)",
        ],
    ),
    Topic(
        slug="longest_increasing_subsequence",
        name="Longest increasing subsequence",
        family="Dynamic programming / sequences",
        module="Dynamic_Programming.lis",
        entry="longest_increasing_subsequence",
        mental_model=(
            "Keep, for every length k, the smallest value that can end an increasing run "
            "of length k. Those tails are sorted, so each new value binary-searches its "
            "slot and either extends the longest run or lowers a tail."
        ),
        invariant=(
            "tails is strictly increasing and tails[k] is the minimum possible last "
            "value of an increasing subsequence of length k + 1 seen so far."
        ),
        complexity=C("O(n log n)", "O(n log n)", "O(n log n)", "O(n)"),
        use_when=(
            "Longest chain under one ordering: envelopes and boxes after sorting by one "
            "dimension, minimum deletions to make an array sorted."
        ),
        avoid_when=(
            "You need the number of LIS (use the O(n^2) DP or a Fenwick tree over values)."
        ),
        pitfalls=[
            "tails is not itself an increasing subsequence of the input; recovering one "
            "needs parent pointers.",
            "bisect_left gives strictly increasing; bisect_right gives non-decreasing.",
            "Russian-doll envelopes: sort width ascending and height descending, or "
            "equal widths chain illegally.",
        ],
        see_also=["lcs_edit_distance", "binary_search"],
        interview=[
            "Longest Increasing Subsequence (LC 300)",
            "Russian Doll Envelopes (LC 354)",
            "Number of Longest Increasing Subsequence (LC 673)",
            "Minimum Operations to Make a Subsequence (LC 1713)",
        ],
    ),
    Topic(
        slug="lcs_edit_distance",
        name="LCS and edit distance",
        family="Dynamic programming / sequences",
        module="Dynamic_Programming.sequence_dp",
        entry="longest_common_subsequence",
        mental_model=(
            "Two strings, two pointers: dp[i][j] answers the question for prefixes a[:i] "
            "and b[:j]. Compare the last characters: a match extends the diagonal, a "
            "mismatch takes the best of dropping one character from either string."
        ),
        invariant="dp[i][j] is the answer for a[:i] and b[:j]; row 0 and column 0 are the empty-prefix base cases.",
        complexity=C("O(n * m)", "O(n * m)", "O(n * m)", "O(n * m), O(m) for the value only"),
        use_when=(
            "Diffs, minimum edits or deletions between two strings, shortest common "
            "supersequence, longest palindromic subsequence (LCS with the reverse)."
        ),
        avoid_when="One string is tiny and the other huge: a different state (e.g. per character of the short one) is cheaper.",
        pitfalls=[
            "Off-by-one: dp has (n + 1) x (m + 1) cells and compares a[i - 1] with b[j - 1].",
            "The edit-distance base row is dp[0][j] = j, not 0: turning '' into b[:j] costs j inserts.",
            "With one rolling row, the diagonal dp[i-1][j-1] is overwritten before it is "
            "read unless you carry it in a variable.",
            "Subsequence (gaps allowed) is not substring (contiguous): longest common "
            "substring resets to 0 on a mismatch.",
        ],
        see_also=["longest_increasing_subsequence", "kmp"],
        interview=[
            "Longest Common Subsequence (LC 1143)",
            "Edit Distance (LC 72)",
            "Delete Operation for Two Strings (LC 583)",
            "Longest Palindromic Subsequence (LC 516)",
        ],
    ),
    Topic(
        slug="matrix_chain",
        name="Interval DP (matrix chain)",
        family="Dynamic programming / intervals",
        module="Dynamic_Programming.interval_dp",
        entry="matrix_chain_order",
        mental_model=(
            "The answer for a range [i, j] is decided by which split k happens last. Try "
            "every k, combine the two sub-ranges, and fill ranges in order of length so "
            "the pieces are always ready."
        ),
        invariant="cost[i][j] is final once every shorter range has been filled.",
        complexity=C("O(n^3)", "O(n^3)", "O(n^3)", "O(n^2)"),
        use_when=(
            "Merging or splitting a sequence where the order of operations matters: "
            "burst balloons, merge stones, minimum cost to cut a stick, palindrome partitioning."
        ),
        avoid_when="n is beyond a few hundred; look for a greedy or a monotone-split speed-up.",
        pitfalls=[
            "Iterating i and j in plain row order reads ranges that are not filled yet; "
            "iterate by length (or i downwards, j upwards).",
            "Burst Balloons: choose the balloon burst LAST in the range, not first, so "
            "its neighbours are the range boundaries.",
            "Pad the input with sentinels (1s, or the stick ends) to avoid boundary cases.",
        ],
        see_also=["knapsack", "lcs_edit_distance"],
        interview=[
            "Burst Balloons (LC 312)",
            "Minimum Cost to Cut a Stick (LC 1547)",
            "Minimum Cost to Merge Stones (LC 1000)",
            "Matrix chain multiplication (GfG)",
        ],
    ),
    Topic(
        slug="bitmask_tsp",
        name="Bitmask DP (travelling salesman)",
        family="Dynamic programming / bitmask",
        module="Dynamic_Programming.bitmask_dp",
        entry="travelling_salesman",
        mental_model=(
            "When n <= 20, a set of chosen items fits in an integer. The state is "
            "(which items are used, where you are now); the order inside the set no "
            "longer matters, which collapses n! orders into 2^n * n states."
        ),
        invariant="best[mask][v] is the shortest path from 0 visiting exactly mask and ending at v.",
        complexity=C("O(2^n * n^2)", "O(2^n * n^2)", "O(2^n * n^2)", "O(2^n * n)"),
        use_when=(
            "Assignments and orderings over at most about 20 items: TSP, shortest path "
            "visiting all nodes, matching students to bikes, partition into k equal subsets."
        ),
        avoid_when="n > 20: 2^n states no longer fit in memory or time.",
        pitfalls=[
            "Masks must be processed so that every submask is done first; increasing "
            "integer order guarantees it for 'add one bit' transitions.",
            "1 << n with n = 20 is a million states times n: use lists, not dicts.",
            "Remember the return edge to the start for a tour; a path has no return edge.",
        ],
        see_also=["bit_tricks", "knapsack"],
        interview=[
            "Shortest Path Visiting All Nodes (LC 847)",
            "Find the Shortest Superstring (LC 943)",
            "Partition to K Equal Sum Subsets (LC 698)",
            "Campus Bikes II (LC 1066)",
        ],
    ),
]
