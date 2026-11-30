from Linear.arrays import MyArray as Array
from Non_Linear.graphs.dfs_iter import dfs_orders
from Non_Linear.graphs.directed.weighted.directed_weighted_graph_base import DirectedWeightedGraph

INF = float('inf')


def bfs(graph: DirectedWeightedGraph, start: int) -> Array:
    """
    Breadth-First Search (BFS) for directed weighted graph.
    Ignores weights, traverses level by level.

    Args:
        graph (DirectedWeightedGraph): The graph instance.
        start (int): Starting vertex.

    Returns:
        Array: BFS traversal order.

    Time Complexity: O(V + E)
    """
    graph._validate_vertex(start)
    V = graph.vertex_count()

    visited = Array()
    for _ in range(V):
        visited.append(False)

    result = Array()
    queue = Array()

    visited.set(start, True)
    queue.append(start)

    while len(queue) > 0:
        node = queue.get(0)
        queue.delete(0)
        result.append(node)

        for i in range(len(graph.adj[node])):
            neighbor, _ = graph.adj[node].get(i)
            if not visited.get(neighbor):
                visited.set(neighbor, True)
                queue.append(neighbor)

    return result


def dfs(graph: DirectedWeightedGraph, start: int) -> Array:
    """
    Depth-First Search; ignores weights. Iterative (see dfs_iter.py), so it is
    not limited by Python's recursion limit.

    Returns:
        Array: vertices in the order DFS first visits them.

    Time Complexity: O(V + E)
    """
    graph._validate_vertex(start)
    visited = [False] * graph.vertex_count()
    preorder, _ = dfs_orders(_neighbours(graph), start, visited)
    return _array(preorder)


def has_path(graph: DirectedWeightedGraph, u: int, v: int) -> bool:
    """
    Check if there is a path from u to v (iterative DFS).

    Time Complexity: O(V + E)
    """
    graph._validate_vertex(u)
    graph._validate_vertex(v)
    if u == v:
        return True
    visited = [False] * graph.vertex_count()
    dfs_orders(_neighbours(graph), u, visited)
    return visited[v]


def _transpose(graph: DirectedWeightedGraph) -> DirectedWeightedGraph:
    """
    Compute the transpose of a directed graph (reverse all edges).
    """
    V = graph.vertex_count()
    g_transpose = DirectedWeightedGraph(V)
    for u in range(V):
        for i in range(len(graph.adj[u])):
            v, w = graph.adj[u].get(i)
            g_transpose.add_edge(v, u, w)
    return g_transpose


def connected_components(graph: DirectedWeightedGraph) -> Array:
    """
    Find strongly connected components (SCCs) using Kosaraju's algorithm:
    order vertices by DFS finishing time, then DFS the transpose in reverse
    finishing order; each tree of the second pass is one SCC. Both passes are
    iterative.

    Returns:
        Array: Each element is an Array representing a strongly connected component.

    Time Complexity: O(V + E)
    """
    V = graph.vertex_count()
    visited = [False] * V
    order: list[int] = []
    for u in range(V):
        if not visited[u]:
            order.extend(dfs_orders(_neighbours(graph), u, visited)[1])

    g_transpose = _transpose(graph)
    visited = [False] * V
    scc_list = Array()
    for u in reversed(order):
        if not visited[u]:
            scc_list.append(_array(dfs_orders(_neighbours(g_transpose), u, visited)[0]))
    return scc_list


def dijkstra(graph: DirectedWeightedGraph, start: int) -> Array:
    """
    Dijkstra's algorithm for single-source shortest paths (non-negative weights).

    Args:
        graph (DirectedWeightedGraph): The graph instance.
        start (int): The source vertex.

    Returns:
        Array: Distance array with shortest distances from start to all vertices.

    Time Complexity: O(V²)
    """
    graph._validate_vertex(start)
    V = graph.vertex_count()

    dist = Array()
    visited = Array()
    for _ in range(V):
        dist.append(INF)
        visited.append(False)
    dist.set(start, 0)

    def get_min_vertex():
        min_vertex = -1
        min_value = INF
        for i in range(V):
            if not visited.get(i) and dist.get(i) < min_value:
                min_value = dist.get(i)
                min_vertex = i
        return min_vertex

    for _ in range(V):
        u = get_min_vertex()
        if u == -1:
            break
        visited.set(u, True)
        for i in range(len(graph.adj[u])):
            v, w = graph.adj[u].get(i)
            if not visited.get(v) and dist.get(u) + w < dist.get(v):
                dist.set(v, dist.get(u) + w)

    return dist


def bellman_ford(graph: DirectedWeightedGraph, start: int):
    """
    Bellman-Ford algorithm for single-source shortest paths.
    Handles negative weights and detects negative cycles.

    Args:
        graph (DirectedWeightedGraph): The graph instance.
        start (int): The source vertex.

    Returns:
        (Array, bool): Distance array and negative cycle flag.
    """
    graph._validate_vertex(start)
    V = graph.vertex_count()
    E = graph.edges()

    dist = Array()
    for _ in range(V):
        dist.append(INF)
    dist.set(start, 0)

    # Relax edges V-1 times
    for _ in range(V - 1):
        for u, v, w in E:
            if dist.get(u) != INF and dist.get(u) + w < dist.get(v):
                dist.set(v, dist.get(u) + w)

    # Check for negative cycles
    has_negative_cycle = False
    for u, v, w in E:
        if dist.get(u) != INF and dist.get(u) + w < dist.get(v):
            has_negative_cycle = True
            break

    return dist, has_negative_cycle


def floyd_warshall(graph: DirectedWeightedGraph) -> Array:
    """
    Floyd-Warshall algorithm for all-pairs shortest paths.

    Args:
        graph (DirectedWeightedGraph): The graph instance.

    Returns:
        Array: A 2D Array where dist[i][j] is the shortest distance from i to j.

    Time Complexity: O(V³)
    Space Complexity: O(V²)
    """
    V = graph.vertex_count()

    # Initialize distance matrix
    dist = Array()
    for i in range(V):
        row = Array()
        for j in range(V):
            if i == j:
                row.append(0)
            else:
                row.append(INF)
        dist.append(row)

    # Set initial distances from edges
    for u in range(V):
        for i in range(len(graph.adj[u])):
            v, w = graph.adj[u].get(i)
            # min(): a positive self-loop must not replace the 0 on the diagonal.
            if w < dist.get(u).get(v):
                dist.get(u).set(v, w)

    # Core Floyd-Warshall updates
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist.get(i).get(k) + dist.get(k).get(j) < dist.get(i).get(j):
                    dist.get(i).set(j, dist.get(i).get(k) + dist.get(k).get(j))

    return dist

def _neighbours(graph):
    """Adjacency of each vertex as a plain list of neighbour ids (weights dropped)."""
    def of(u: int) -> list[int]:
        return [graph.adj[u].get(i)[0] for i in range(len(graph.adj[u]))]
    return of


def _array(values) -> Array:
    result = Array()
    for value in values:
        result.append(value)
    return result
