from Non_Linear.graphs.undirected.undirected_graph_base import Graph

UNCOLOURED = -1


def two_coloring(graph: Graph) -> list[int] | None:
    """
    Colour every vertex 0 or 1 so that each edge joins two different colours.

    Breadth-first search, one connected component at a time. The first vertex of
    a component gets colour 0, and every neighbour of a vertex gets the opposite
    colour. Meeting an edge whose two ends already share a colour means the
    component contains an odd cycle, and no two-colouring exists.

    Within a connected component the colouring is forced once one vertex is
    fixed, so the answer is canonical: the smallest vertex of every component
    has colour 0, whatever order the neighbours are stored in.

    Args:
        graph: the undirected graph to colour. It is not modified.

    Returns:
        list[int] | None: `colour[v]` in {0, 1} for every vertex v, or None if
        the graph is not bipartite (it has an odd cycle; a self-loop counts as
        one of length 1). An isolated vertex gets colour 0.

    Raises:
        TypeError: if `graph` is not an undirected Graph.

    Time Complexity: O(V + E). Space Complexity: O(V).
    """
    if not isinstance(graph, Graph):
        raise TypeError(f"graph must be an undirected Graph, got {type(graph).__name__}")

    n = graph.vertex_count()
    colour = [UNCOLOURED] * n

    for start in range(n):
        if colour[start] != UNCOLOURED:
            continue

        # Each vertex is enqueued at most once, so a list read from a moving
        # `head` index is a queue whose dequeue costs O(1).
        colour[start] = 0
        queue = [start]
        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            for v in graph.neighbors(u):
                if colour[v] == UNCOLOURED:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return None  # both ends of edge u - v have the same colour
    return colour


def is_bipartite(graph: Graph) -> bool:
    """
    Report whether the vertices split into two sides with every edge crossing.

    Args:
        graph: the undirected graph to test. It is not modified.

    Returns:
        bool: True if `two_coloring(graph)` finds a colouring, False if the graph
        has an odd cycle.

    Raises:
        TypeError: if `graph` is not an undirected Graph.

    Time Complexity: O(V + E). Space Complexity: O(V).
    """
    return two_coloring(graph) is not None
