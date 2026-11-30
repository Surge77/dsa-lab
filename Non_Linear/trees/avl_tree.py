from typing import Any


class AVLNode:
    """
    One node of an AVL tree.

    Attributes:
        key: the stored value; keys in one tree must be mutually comparable with <.
        left, right (AVLNode | None): the subtrees.
        height (int): edges on the longest path down to a leaf. A leaf has height 0 and an
            empty subtree counts as -1, the same convention as BST.height().
    """

    def __init__(self, key: Any) -> None:
        """Create a leaf holding `key`. O(1)."""
        self.key = key
        self.left: AVLNode | None = None
        self.right: AVLNode | None = None
        self.height = 0

    def __repr__(self) -> str:
        return f"AVLNode({self.key!r}, height={self.height})"


def _height(node: AVLNode | None) -> int:
    """Return the stored height of `node`, or -1 for an empty subtree. O(1)."""
    if node is None:
        return -1
    return node.height


def _update_height(node: AVLNode) -> None:
    """Recompute `node.height` from its children's stored heights. O(1)."""
    node.height = 1 + max(_height(node.left), _height(node.right))


def _balance_factor(node: AVLNode) -> int:
    """Return height(left) - height(right): positive means left-heavy. O(1)."""
    return _height(node.left) - _height(node.right)


def _rotate_right(node: AVLNode) -> AVLNode:
    """
    Rotate the subtree rooted at `node` to the right and return its new root.

    The left child (the pivot) moves up; `node` becomes the pivot's right child; the
    pivot's old right subtree (keys between pivot and node) becomes `node`'s left child.
    Inorder order is unchanged. Heights are fixed bottom-up: `node` first, because it is
    now the child. O(1).
    """
    pivot = node.left
    middle = pivot.right
    pivot.right = node
    node.left = middle
    _update_height(node)
    _update_height(pivot)
    return pivot


def _rotate_left(node: AVLNode) -> AVLNode:
    """Mirror image of _rotate_right: lift `node.right` and return it. O(1)."""
    pivot = node.right
    middle = pivot.left
    pivot.left = node
    node.right = middle
    _update_height(node)
    _update_height(pivot)
    return pivot


def _rebalance(node: AVLNode) -> AVLNode:
    """
    Restore the AVL property at `node` and return the root of the repaired subtree.

    Both children must already be valid AVL trees whose heights differ by at most 2,
    which is exactly the state one insert or delete below `node` can leave behind.

    * left-heavy (+2): if the left child leans right, rotate it left first (left-right
      case), then rotate `node` right;
    * right-heavy (-2): the mirror image (right-left case, then rotate left).

    A child with balance 0 (only possible after a delete) needs the SINGLE rotation;
    a double rotation there would leave the subtree unbalanced. O(1).
    """
    _update_height(node)
    balance = _balance_factor(node)

    if balance > 1:
        if _balance_factor(node.left) < 0:
            node.left = _rotate_left(node.left)
        return _rotate_right(node)

    if balance < -1:
        if _balance_factor(node.right) > 0:
            node.right = _rotate_right(node.right)
        return _rotate_left(node)

    return node


class AVLTree:
    """
    A self-balancing binary search tree.

    After every insert and delete, each node on the path back up to the root is
    rebalanced, so the heights of any node's two subtrees differ by at most one and the
    whole tree stays O(log n) tall. Duplicate keys are ignored.

    Attributes:
        root (AVLNode | None): the root node, or None for an empty tree.
    """

    def __init__(self) -> None:
        """Create an empty tree. O(1)."""
        self.root: AVLNode | None = None
        self._size = 0

    def __len__(self) -> int:
        """Return the number of keys stored. O(1)."""
        return self._size

    def height(self) -> int:
        """Return the height of the tree: -1 when empty, 0 for a single node. O(1)."""
        return _height(self.root)

    def contains(self, key: Any) -> bool:
        """
        Return True if `key` is stored in the tree.

        O(log n) time, O(1) space. Raises ValueError if `key` is None.
        """
        self._check_key(key)
        node = self.root
        while node is not None:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return True
        return False

    def insert(self, key: Any) -> bool:
        """
        Add `key`, rebalancing on the way back up.

        Returns True if the key was added, False if it was already present.
        O(log n) time, O(log n) recursion. Raises ValueError if `key` is None.
        """
        self._check_key(key)
        before = self._size
        self.root = self._insert(self.root, key)
        return self._size > before

    def delete(self, key: Any) -> bool:
        """
        Remove `key`, rebalancing on the way back up.

        Returns True if the key was removed, False if it was not present.
        O(log n) time, O(log n) recursion. Raises ValueError if `key` is None.
        """
        self._check_key(key)
        before = self._size
        self.root = self._delete(self.root, key)
        return self._size < before

    def inorder(self) -> list[Any]:
        """Return every key in ascending order. O(n) time and space."""
        result: list[Any] = []
        self._collect_inorder(self.root, result)
        return result

    def _collect_inorder(self, node: AVLNode | None, result: list[Any]) -> None:
        """Append the keys of the subtree at `node` to `result`, in order. O(size)."""
        if node is None:
            return
        self._collect_inorder(node.left, result)
        result.append(node.key)
        self._collect_inorder(node.right, result)

    def _insert(self, node: AVLNode | None, key: Any) -> AVLNode:
        """Insert into the subtree at `node` and return its (possibly new) root."""
        if node is None:
            self._size += 1
            return AVLNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node  # duplicate: nothing changed below, so nothing to rebalance
        return _rebalance(node)

    def _delete(self, node: AVLNode | None, key: Any) -> AVLNode | None:
        """Delete from the subtree at `node` and return its (possibly new) root."""
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                self._size -= 1
                return node.right
            if node.right is None:
                self._size -= 1
                return node.left
            # Two children: copy the inorder successor up, then delete it from the right.
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return _rebalance(node)

    def _check_key(self, key: Any) -> None:
        """Raise ValueError if `key` is None, which cannot be ordered against other keys."""
        if key is None:
            raise ValueError("key must not be None")
