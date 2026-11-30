from Linear.arrays import MyArray as Array
from Non_Linear.graphs.dfs_iter import bridges_and_cut_vertices
from Non_Linear.graphs.undirected.weighted.undirected_weighted_graph_base import (
    UndirectedWeightedGraph,
)

INF = float('inf')

def find_bridges(graph: UndirectedWeightedGraph):
    """
    Find all bridges using Tarjan's low-link DFS (iterative; see dfs_iter.py).

    Returns:
        Array: List of bridges as (u, v) pairs.

    Time Complexity: O(V + E)
    """
    bridges, _ = bridges_and_cut_vertices(_neighbours(graph), graph.vertex_count())
    result = Array()
    for edge in bridges:
        result.append(edge)
    return result


def find_articulation_points(graph: UndirectedWeightedGraph):
    """
    Find articulation points using Tarjan's low-link DFS (iterative).

    Returns:
        Array: articulation points in increasing order.

    Time Complexity: O(V + E)
    """
    _, cut = bridges_and_cut_vertices(_neighbours(graph), graph.vertex_count())
    result = Array()
    for u, is_cut in enumerate(cut):
        if is_cut:
            result.append(u)
    return result


def is_connected(graph: UndirectedWeightedGraph) -> bool:
    """
    Check if all vertices with a non-zero degree belong to a single connected component.
    """
    V = graph.vertex_count()

    # Find a vertex with non-zero degree to start BFS
    start = -1
    for i in range(V):
        if graph.degree(i) > 0:
            start = i
            break

    if start == -1:
        return True  # No edges in the graph

    # BFS to check connectivity
    visited = Array()
    for _ in range(V):
        visited.append(False)

    queue = Array()
    visited.set(start, True)
    queue.append(start)

    while len(queue) > 0:
        node = queue.get(0)
        queue.delete(0)
        for j in range(len(graph.adj[node])):
            neighbor, _ = graph.adj[node].get(j)
            if not visited.get(neighbor):
                visited.set(neighbor, True)
                queue.append(neighbor)

    # Check if all non-zero degree vertices are visited
    for i in range(V):
        if graph.degree(i) > 0 and not visited.get(i):
            return False
    return True


def is_eulerian(graph: UndirectedWeightedGraph) -> str:
    """
    Determine if the graph has an Eulerian Path, Circuit, or None.

    Returns:
        str: "Eulerian Circuit", "Eulerian Path", or "Not Eulerian".
    """
    if not is_connected(graph):
        return "Not Eulerian"

    odd_degree_count = 0
    for i in range(graph.vertex_count()):
        if graph.degree(i) % 2 != 0:
            odd_degree_count += 1

    if odd_degree_count == 0:
        return "Eulerian Circuit"
    if odd_degree_count == 2:
        return "Eulerian Path"
    return "Not Eulerian"



def minimum_cut(graph: UndirectedWeightedGraph) -> float:
    """
    Weight of a minimum cut of an undirected weighted graph (Stoer-Wagner).

    A cut splits the vertices into two non-empty sides; its weight is the total
    weight of the edges between them. Each phase grows a set A from one vertex,
    always adding the vertex most tightly connected to A. The last vertex t added
    is separated from everything else by a cut of weight w(t) (its connection to
    A), and that "cut of the phase" is a minimum s-t cut for the last two vertices
    s and t. Merging s and t and repeating V - 1 times finds the global minimum.

    Args:
        graph (UndirectedWeightedGraph): The graph.

    Returns:
        float: Minimum cut weight; 0 if the graph is disconnected or has fewer
        than two vertices.

    Raises:
        ValueError: If an edge weight is negative. The phase argument above relies
        on connections only growing as A grows, which negative weights break.

    Time Complexity: O(V³)
    """
    V = graph.vertex_count()
    if V < 2:
        return 0

    # weight[u][v]: total weight between u and v (parallel edges add up).
    weight = Array()
    for _ in range(V):
        row = Array()
        for _ in range(V):
            row.append(0)
        weight.append(row)
    for u in range(V):
        for i in range(len(graph.adj[u])):
            v, w = graph.adj[u].get(i)
            if w < 0:
                raise ValueError(f"minimum_cut needs non-negative weights; edge ({u}, {v}) has {w}")
            if u != v:
                weight.get(u).set(v, weight.get(u).get(v) + w)

    # Vertices still present after merges, by their original index.
    active = Array()
    for v in range(V):
        active.append(v)

    best = INF
    while len(active) > 1:
        in_a = [False] * V
        connection = [0] * V  # connection[v] = total weight from v into A
        prev = active.get(0)
        last = prev
        for step in range(len(active)):
            # The vertex outside A most tightly connected to A.
            last = -1
            for i in range(len(active)):
                v = active.get(i)
                if not in_a[v] and (last == -1 or connection[v] > connection[last]):
                    last = v
            in_a[last] = True
            if step == len(active) - 1:
                break
            prev = last
            for i in range(len(active)):
                v = active.get(i)
                if not in_a[v]:
                    connection[v] += weight.get(last).get(v)

        best = min(best, connection[last])

        # Merge `last` into `prev`.
        for i in range(len(active)):
            v = active.get(i)
            if v != prev and v != last:
                merged = weight.get(prev).get(v) + weight.get(last).get(v)
                weight.get(prev).set(v, merged)
                weight.get(v).set(prev, merged)
        active.delete(active.index_of(last))

    return best

def _neighbours(graph):
    """Adjacency of each vertex as a plain list of neighbour ids (weights dropped)."""
    def of(u: int) -> list[int]:
        return [graph.adj[u].get(i)[0] for i in range(len(graph.adj[u]))]
    return of
