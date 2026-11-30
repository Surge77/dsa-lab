from Non_Linear.graphs.directed.directed_graph import DirectedGraph

UNVISITED = -1  # discovery number of a vertex Tarjan has not reached yet


def kahn_topological_sort(graph: DirectedGraph) -> list[int]:
    """
    Order the vertices so that every edge u -> v puts u before v (Kahn's algorithm).

    Count every vertex's incoming edges, start from the vertices with none, and
    repeatedly take a ready vertex and "delete" its outgoing edges by lowering
    its neighbours' counts. A neighbour whose count reaches 0 becomes ready.
    If some vertices never become ready, they sit on a cycle or downstream of
    one, and no topological order exists.

    The returned list doubles as the FIFO queue: `order[head:]` holds the vertices
    that are ready but not yet processed, so nothing is ever dequeued from the
    front of a Python list (which would cost O(V) per dequeue).

    Args:
        graph: the directed graph to order. It is not modified.

    Returns:
        list[int]: every vertex exactly once, in an order where each edge points
        forward. Vertices that are ready at the same time come out first-in
        first-out, so the order is one valid answer among possibly many.

    Raises:
        TypeError: if `graph` is not a DirectedGraph.
        ValueError: if the graph has a cycle (a self-loop counts), naming the
            vertices that could not be ordered.

    Time Complexity: O(V + E). Space Complexity: O(V).
    """
    if not isinstance(graph, DirectedGraph):
        raise TypeError(f"graph must be a DirectedGraph, got {type(graph).__name__}")

    n = graph.vertex_count()

    # One pass over every adjacency list. Calling graph.in_degree(v) per vertex
    # instead would rescan every list for every vertex: O(V * E).
    remaining_in = [0] * n
    for u in range(n):
        # Iterate the linked list directly: graph.neighbors(u) rebuilds it with
        # get(i) calls, which costs O(degree^2).
        for v in graph.adj.get(u):
            remaining_in[v] += 1

    order = []
    for u in range(n):
        if remaining_in[u] == 0:
            order.append(u)

    head = 0
    while head < len(order):
        u = order[head]
        head += 1
        for v in graph.adj.get(u):
            remaining_in[v] -= 1
            if remaining_in[v] == 0:
                order.append(v)

    if len(order) < n:
        stuck = []
        for v in range(n):
            if remaining_in[v] > 0:
                stuck.append(v)
        raise ValueError(
            f"graph has a cycle: vertices {stuck} are on a cycle or reachable from one, "
            "so no topological order exists"
        )
    return order


def tarjan_scc(graph: DirectedGraph) -> list[list[int]]:
    """
    Split the vertices into strongly connected components (Tarjan's algorithm).

    One depth-first search numbers vertices in discovery order (`index`) and
    tracks `low[u]`: the smallest discovery number reachable from u's DFS subtree
    using tree edges plus at most one edge back to a vertex still on the stack.
    Every visited vertex is pushed on a stack. When a vertex finishes with
    low[u] == index[u], nothing below it can climb higher, so u is the root of a
    component: pop the stack down to u and that is the component.

    The DFS keeps its own call stack of (vertex, neighbour iterator) frames
    instead of recursing, so a path of thousands of vertices does not hit
    Python's recursion limit.

    Args:
        graph: the directed graph to decompose. It is not modified.

    Returns:
        list[list[int]]: the components, each a list of its vertices, together
        covering every vertex exactly once. Components come out in reverse
        topological order of the condensation: if an edge leads from component
        A to a different component B, B appears before A. Vertex order inside a
        component is not specified.

    Raises:
        TypeError: if `graph` is not a DirectedGraph.

    Time Complexity: O(V + E). Space Complexity: O(V).
    """
    if not isinstance(graph, DirectedGraph):
        raise TypeError(f"graph must be a DirectedGraph, got {type(graph).__name__}")

    n = graph.vertex_count()
    index = [UNVISITED] * n  # discovery number of each vertex
    low = [0] * n            # lowest discovery number u's subtree can reach
    on_stack = [False] * n   # is the vertex on `stack`, i.e. not yet in a component?
    stack = []               # visited vertices whose component is still open
    components = []
    next_index = 0

    for root in range(n):
        if index[root] != UNVISITED:
            continue

        # Each frame is (vertex, iterator over its out-neighbours). The iterator
        # remembers how far through the adjacency list the vertex has got, which
        # is what a recursive call would keep in its local variables.
        index[root] = low[root] = next_index
        next_index += 1
        stack.append(root)
        on_stack[root] = True
        call_stack = [(root, iter(graph.adj.get(root)))]

        while call_stack:
            u, neighbours = call_stack[-1]
            descended = False
            for v in neighbours:
                if index[v] == UNVISITED:
                    # Tree edge: "call" v and resume u's neighbours afterwards.
                    index[v] = low[v] = next_index
                    next_index += 1
                    stack.append(v)
                    on_stack[v] = True
                    call_stack.append((v, iter(graph.adj.get(v))))
                    descended = True
                    break
                if on_stack[v]:
                    # Edge to a vertex in a component that is still open: use its
                    # discovery number, not its low value.
                    low[u] = min(low[u], index[v])
                # Otherwise v already belongs to a finished component; ignore it.
            if descended:
                continue

            # Every neighbour of u is done: "return" from u.
            call_stack.pop()
            if low[u] == index[u]:
                component = []
                while True:
                    w = stack.pop()
                    on_stack[w] = False
                    component.append(w)
                    if w == u:
                        break
                components.append(component)
            if call_stack:
                parent = call_stack[-1][0]
                low[parent] = min(low[parent], low[u])

    return components
