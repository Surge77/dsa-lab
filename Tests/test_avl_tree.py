"""AVL tree: BST behaviour, balance after every operation, and a logarithmic height."""

import math
import random

import pytest

from Non_Linear.trees.avl_tree import AVLTree


def check_balanced(node):
    """Return the subtree height, asserting order, stored heights and balance on the way."""
    if node is None:
        return -1
    left = check_balanced(node.left)
    right = check_balanced(node.right)
    assert abs(left - right) <= 1, f"unbalanced at {node.key}"
    assert node.height == 1 + max(left, right), f"stale height at {node.key}"
    if node.left is not None:
        assert node.left.key < node.key
    if node.right is not None:
        assert node.right.key > node.key
    return 1 + max(left, right)


def test_insert_contains_inorder():
    tree = AVLTree()
    for key in [5, 3, 8, 1, 4, 7, 9]:
        assert tree.insert(key)
    assert not tree.insert(5)  # duplicates are ignored
    assert tree.inorder() == [1, 3, 4, 5, 7, 8, 9]
    assert len(tree) == 7
    assert tree.contains(4) and not tree.contains(6)


@pytest.mark.parametrize("keys", [range(1, 4), range(3, 0, -1), [1, 3, 2], [3, 1, 2]])
def test_each_rotation_case(keys):
    tree = AVLTree()
    for key in keys:
        tree.insert(key)
    assert tree.root.key == 2
    assert tree.height() == 1


def test_sorted_inserts_stay_logarithmic():
    tree = AVLTree()
    n = 5000
    for key in range(n):
        tree.insert(key)
    assert tree.height() <= 1.45 * math.log2(n + 2)
    check_balanced(tree.root)


def test_delete():
    tree = AVLTree()
    for key in range(1, 11):
        tree.insert(key)
    assert tree.delete(4)
    assert not tree.delete(4)
    assert tree.inorder() == [1, 2, 3, 5, 6, 7, 8, 9, 10]
    check_balanced(tree.root)


def test_none_key_is_rejected():
    with pytest.raises(ValueError):
        AVLTree().insert(None)


def test_random_operations_against_a_set():
    rng = random.Random(31)
    for _ in range(200):
        tree, reference = AVLTree(), set()
        for _ in range(80):
            key = rng.randint(0, 40)
            if rng.random() < 0.6:
                assert tree.insert(key) == (key not in reference)
                reference.add(key)
            else:
                assert tree.delete(key) == (key in reference)
                reference.discard(key)
        assert tree.inorder() == sorted(reference)
        assert len(tree) == len(reference)
        check_balanced(tree.root)
