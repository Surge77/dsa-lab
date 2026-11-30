"""
Iterative depth-first search shared by the graph classes.

A recursive DFS needs one Python stack frame per vertex on the current path, so
a path or a long chain of more than about 1000 vertices raises RecursionError.
These helpers keep their own stack of (vertex, next neighbour index) frames and
visit vertices in exactly the order the recursive version would: neighbours are
tried in adjacency order, and a vertex finishes only after all its descendants.

`neighbours(u)` returns u's adjacency as an indexable sequence. `visited` is a
list of booleans shared across calls, so one array can drive a whole-graph loop.
"""

from collections.abc import Callable, Sequence

Neighbours = Callable[[int], Sequence[int]]


def dfs_orders(neighbours: Neighbours, start: int, visited: list[bool]) -> tuple[list[int], list[int]]:
    """
    Run one DFS from `start` over unvisited vertices.

    Returns (preorder, postorder): the order vertices were first reached, and the
    order they finished. Marks every reached vertex in `visited`.
    """
    preorder: list[int] = []
    postorder: list[int] = []
    visited[start] = True
    preorder.append(start)
    stack: list[tuple[int, Sequence[int], int]] = [(start, neighbours(start), 0)]
    while stack:
        u, adj, i = stack[-1]
        if i == len(adj):
            stack.pop()
            postorder.append(u)
            continue
        stack[-1] = (u, adj, i + 1)
        v = adj[i]
        if not visited[v]:
            visited[v] = True
            preorder.append(v)
            stack.append((v, neighbours(v), 0))
    return preorder, postorder


def has_directed_cycle(neighbours: Neighbours, n: int) -> bool:
    """
    True if the directed graph on vertices 0..n-1 has a cycle.

    Three colours: 0 unvisited, 1 on the current DFS path, 2 finished. An edge to
    a vertex coloured 1 is a back edge, which closes a cycle.
    """
    colour = [0] * n
    for root in range(n):
        if colour[root]:
            continue
        colour[root] = 1
        stack: list[tuple[int, Sequence[int], int]] = [(root, neighbours(root), 0)]
        while stack:
            u, adj, i = stack[-1]
            if i == len(adj):
                stack.pop()
                colour[u] = 2
                continue
            stack[-1] = (u, adj, i + 1)
            v = adj[i]
            if colour[v] == 1:
                return True
            if colour[v] == 0:
                colour[v] = 1
                stack.append((v, neighbours(v), 0))
    return False


def bridges_and_cut_vertices(
    neighbours: Neighbours, n: int
) -> tuple[list[tuple[int, int]], list[bool]]:
    """
    Tarjan's low-link DFS over an undirected graph on vertices 0..n-1.

    disc[u] is u's discovery time; low[u] is the smallest discovery time reachable
    from u's DFS subtree using at most one back edge. For a tree edge p-u:
      * p-u is a bridge when low[u] > disc[p];
      * a non-root p is a cut vertex when low[u] >= disc[p];
      * a root is a cut vertex when it has more than one DFS child.

    Returns (bridges as (parent, child) pairs in finishing order, is_cut_vertex).
    Assumes no parallel edges (the graph classes reject them).
    """
    disc = [-1] * n
    low = [-1] * n
    parent = [-1] * n
    children = [0] * n
    cut = [False] * n
    bridges: list[tuple[int, int]] = []
    time = 0
    for root in range(n):
        if disc[root] != -1:
            continue
        disc[root] = low[root] = time
        time += 1
        stack: list[tuple[int, Sequence[int], int]] = [(root, neighbours(root), 0)]
        while stack:
            u, adj, i = stack[-1]
            if i < len(adj):
                stack[-1] = (u, adj, i + 1)
                v = adj[i]
                if disc[v] == -1:
                    parent[v] = u
                    children[u] += 1
                    disc[v] = low[v] = time
                    time += 1
                    stack.append((v, neighbours(v), 0))
                elif v != parent[u]:
                    low[u] = min(low[u], disc[v])
                continue
            stack.pop()
            p = parent[u]
            if p != -1:
                low[p] = min(low[p], low[u])
                if low[u] > disc[p]:
                    bridges.append((p, u))
                if parent[p] != -1 and low[u] >= disc[p]:
                    cut[p] = True
        if children[root] > 1:
            cut[root] = True
    return bridges, cut
