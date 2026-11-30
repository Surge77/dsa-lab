"""
Iterative depth-first search shared by the graph classes.

A recursive DFS needs one Python stack frame per vertex on the current path, so
a path or a long chain of more than about 1000 vertices raises RecursionError.
These helpers keep their own stack instead. Each frame holds a vertex and a
lazy iterator over its adjacency list, which is the explicit form of "where the
recursive call was up to": a frame costs O(1) memory, rows are read once in
O(degree), and a search can stop the moment it finds what it wants. Vertices
are visited in exactly the order the recursive version visits them.

`neighbours(u)` returns an iterable over u's neighbour ids, read lazily, e.g.
`iter(graph.adj[u])` for a linked-list row.
"""

from collections.abc import Callable, Iterable, Iterator

Neighbours = Callable[[int], Iterable[int]]
_DONE = -1  # next() default when a row is exhausted; vertex ids are >= 0


def weighted_neighbours(graph) -> Neighbours:
    """Adapter for graphs whose rows hold (neighbour, weight) pairs: drop the weights."""

    def of(u: int) -> Iterator[int]:
        return (v for v, _ in graph.adj[u])

    return of


def dfs_orders(neighbours: Neighbours, start: int, visited: list[bool]) -> tuple[list[int], list[int]]:
    """
    Run one DFS from `start` over unvisited vertices.

    Returns (preorder, postorder): the order vertices were first reached, and the
    order they finished. Marks every reached vertex in `visited`.

    Time O(V + E) over the reached part; extra space O(V) for the stack.
    """
    preorder = [start]
    postorder: list[int] = []
    visited[start] = True
    stack: list[tuple[int, Iterator[int]]] = [(start, iter(neighbours(start)))]
    while stack:
        u, rest = stack[-1]
        v = next(rest, _DONE)
        if v == _DONE:
            stack.pop()
            postorder.append(u)
        elif not visited[v]:
            visited[v] = True
            preorder.append(v)
            stack.append((v, iter(neighbours(v))))
    return preorder, postorder


def reaches(neighbours: Neighbours, start: int, target: int, n: int) -> bool:
    """
    True if `target` is reachable from `start`. Depth-first, and it stops as soon
    as the target is discovered, reading no more of the graph than it must.
    """
    if start == target:
        return True
    visited = [False] * n
    visited[start] = True
    stack: list[Iterator[int]] = [iter(neighbours(start))]
    while stack:
        v = next(stack[-1], _DONE)
        if v == _DONE:
            stack.pop()
        elif not visited[v]:
            if v == target:
                return True
            visited[v] = True
            stack.append(iter(neighbours(v)))
    return False


def directed_finish_order(neighbours: Neighbours, n: int) -> list[int] | None:
    """
    DFS finishing order of a directed graph on vertices 0..n-1, or None if it has
    a cycle. Reversed, the finishing order of a DAG is a topological order.

    Three colours: 0 unvisited, 1 on the current DFS path, 2 finished. An edge to
    a vertex coloured 1 is a back edge, which closes a cycle. One pass answers
    both "is there a cycle?" and "what order?".
    """
    colour = [0] * n
    finish: list[int] = []
    for root in range(n):
        if colour[root]:
            continue
        colour[root] = 1
        stack: list[tuple[int, Iterator[int]]] = [(root, iter(neighbours(root)))]
        while stack:
            u, rest = stack[-1]
            v = next(rest, _DONE)
            if v == _DONE:
                stack.pop()
                colour[u] = 2
                finish.append(u)
            elif colour[v] == 1:
                return None
            elif colour[v] == 0:
                colour[v] = 1
                stack.append((v, iter(neighbours(v))))
    return finish


def has_directed_cycle(neighbours: Neighbours, n: int) -> bool:
    """True if the directed graph on vertices 0..n-1 has a cycle (a self-loop counts)."""
    return directed_finish_order(neighbours, n) is None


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

    Time O(V + E); extra space O(V).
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
        stack: list[tuple[int, Iterator[int]]] = [(root, iter(neighbours(root)))]
        while stack:
            u, rest = stack[-1]
            v = next(rest, _DONE)
            if v != _DONE:
                if disc[v] == -1:
                    parent[v] = u
                    children[u] += 1
                    disc[v] = low[v] = time
                    time += 1
                    stack.append((v, iter(neighbours(v))))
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
