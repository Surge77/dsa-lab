"""Curriculum entries for structures built on top of the basic ones: AVL tree and LRU cache."""

from curriculum.schema import Complexity, Topic

C = Complexity

ADVANCED_STRUCTURE_TOPICS: list[Topic] = [
    # ------------------------------------------------------------ AVL tree
    Topic(
        slug="avl_tree",
        name="AVL tree",
        family="Structures / trees",
        module="Non_Linear.trees.avl_tree",
        entry="AVLTree",
        mental_model=(
            "A BST that refuses to lean. Every node remembers its height, and after an "
            "insert or delete each node on the way back up checks whether one side is "
            "two levels taller than the other. If so, one or two rotations lift the "
            "tall side, so the height stays within about 1.44 log2 n."
        ),
        invariant=(
            "BST order holds, every node's height is 1 + max(child heights), and at "
            "every node |height(left) - height(right)| <= 1."
        ),
        complexity=C("O(log n)", "O(log n)", "O(log n)", "O(n)"),
        use_when=(
            "An ordered set with guaranteed O(log n) insert, delete and lookup when the "
            "keys may arrive sorted, plus in-order iteration, floor and ceiling."
        ),
        avoid_when=(
            "Only membership is needed (a hash set is O(1)), or the data is static (sort "
            "it once and binary search)."
        ),
        pitfalls=[
            "Rotations must update the lower node's height before the upper one, "
            "because the upper height is computed from the lower.",
            "Left-right and right-left cases need two rotations: first rotate the child, "
            "then the node. A single rotation leaves the tree unbalanced the other way.",
            "Delete can unbalance every ancestor on the path, not just one: rebalance "
            "all the way up, unlike insert where one fix suffices.",
            "Height of an empty subtree must be 0 (or -1) consistently; mixing the two "
            "gives balance factors off by one.",
        ],
        see_also=["bst", "binary_tree", "tree_sort"],
        interview=[
            "Balanced Binary Tree (LC 110)",
            "Convert Sorted Array to Binary Search Tree (LC 108)",
            "Contains Duplicate III (LC 220) - ordered set",
            "My Calendar I (LC 729) - ordered set",
        ],
    ),
    # ----------------------------------------------------------- LRU cache
    Topic(
        slug="lru_cache",
        name="LRU cache",
        family="Structures / hashing",
        module="Hash.lru_cache",
        entry="LRUCache",
        mental_model=(
            "A hash map for O(1) lookup glued to a doubly linked list for O(1) "
            "reordering. The list runs from most to least recently used; a hit moves "
            "its node to the front, and a put past capacity evicts the node at the back."
        ),
        invariant=(
            "The map and the list hold the same keys; the list is ordered by last use, "
            "most recent first; len <= capacity after every operation."
        ),
        complexity=C("O(1)", "O(1)", "O(1)", "O(capacity)"),
        use_when=(
            "Bounded caches where recent items are likely to be reused: page caches, "
            "memoising expensive calls under a memory limit."
        ),
        avoid_when=(
            "Access frequency matters more than recency (use LFU), or there is no size "
            "limit (a plain map is enough)."
        ),
        pitfalls=[
            "get must also move the node to the front; forgetting it turns the cache "
            "into FIFO.",
            "put on an existing key updates the value and moves it to the front; it "
            "must not evict anything.",
            "Evicting means removing from both the list and the map. The node must "
            "store its key, or the map entry cannot be found.",
            "Sentinel head and tail nodes remove every empty-list special case from "
            "unlink and push-front.",
        ],
        see_also=["hashmap", "doubly_linked_list"],
        interview=[
            "LRU Cache (LC 146)",
            "LFU Cache (LC 460)",
            "Design Browser History (LC 1472)",
        ],
    ),
]
