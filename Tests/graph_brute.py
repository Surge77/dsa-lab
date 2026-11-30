"""Brute-force graph references shared by the Kahn, Tarjan and bipartite tests."""

import itertools


def reachability(n, edges):
    """reach[i][j]: j is reachable from i (every vertex reaches itself)."""
    reach = [[i == j for j in range(n)] for i in range(n)]
    for u, v in edges:
        reach[u][v] = True
    for k, i, j in itertools.product(range(n), repeat=3):
        if reach[i][k] and reach[k][j]:
            reach[i][j] = True
    return reach


def has_cycle(n, edges):
    reach = reachability(n, edges)
    return any(u == v or reach[v][u] for u, v in edges)


def sccs(n, edges):
    reach = reachability(n, edges)
    return {frozenset(j for j in range(n) if reach[i][j] and reach[j][i]) for i in range(n)}


def two_colourable(n, edges):
    return any(
        all((mask >> u) & 1 != (mask >> v) & 1 for u, v in edges) for mask in range(1 << n)
    )
