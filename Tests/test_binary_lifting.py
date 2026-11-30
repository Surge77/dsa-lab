"""Binary lifting LCA and k-th ancestor, against walking parent pointers."""

import random

import pytest

from Non_Linear.trees.binary_lifting import BinaryLifting


def random_tree(rng, n):
    return [(rng.randrange(v), v) for v in range(1, n)]  # parent < child, rooted at 0


def parents_of(n, edges):
    parent = [-1] * n
    for p, c in edges:
        parent[c] = p
    return parent


def naive_ancestors(parent, v):
    path = [v]
    while parent[path[-1]] != -1:
        path.append(parent[path[-1]])
    return path


def test_small_tree():
    #       0
    #     1   2
    #    3 4   5
    lifting = BinaryLifting(6, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)])
    assert lifting.lca(3, 4) == 1
    assert lifting.lca(3, 5) == 0
    assert lifting.lca(4, 1) == 1
    assert lifting.kth_ancestor(5, 2) == 0
    assert lifting.kth_ancestor(5, 3) == -1
    assert lifting.distance(3, 5) == 4


def test_random_trees_against_naive_walk():
    rng = random.Random(95)
    for _ in range(100):
        n = rng.randint(1, 40)
        edges = random_tree(rng, n)
        rng.shuffle(edges)
        lifting = BinaryLifting(n, edges)
        parent = parents_of(n, edges)
        for _ in range(30):
            a, b = rng.randrange(n), rng.randrange(n)
            up_a, up_b = naive_ancestors(parent, a), naive_ancestors(parent, b)
            assert lifting.lca(a, b) == next(x for x in up_a if x in up_b)
            k = rng.randint(0, n)
            assert lifting.kth_ancestor(a, k) == (up_a[k] if k < len(up_a) else -1)


def test_deep_path():
    n = 20_000
    lifting = BinaryLifting(n, [(i, i + 1) for i in range(n - 1)])
    assert lifting.lca(n - 1, n // 2) == n // 2
    assert lifting.kth_ancestor(n - 1, n - 1) == 0


def test_invalid_trees():
    with pytest.raises(ValueError):
        BinaryLifting(3, [(0, 1)])
    with pytest.raises(ValueError):
        BinaryLifting(4, [(0, 1), (1, 0), (2, 3)])
    with pytest.raises(ValueError):
        BinaryLifting(2, [(0, 1)], root=2)
