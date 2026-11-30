"""Curriculum entries for graph algorithms that are not methods of a graph class."""

from curriculum.schema import Complexity, Topic

C = Complexity

GRAPH_ALGORITHM_TOPICS: list[Topic] = [
    Topic(
        slug="kahn_topological_sort",
        name="Topological sort (Kahn's algorithm)",
        family="Structures / graphs",
        module="Non_Linear.graphs.directed.ordering",
        entry="kahn_topological_sort",
        mental_model=(
            "Peel the graph from its sources. A vertex with no incoming edges "
            "depends on nothing, so it can go next; removing it lowers its "
            "neighbours' in-degrees and may free them in turn. Whatever never "
            "reaches in-degree 0 is stuck on a cycle, so the same loop that "
            "builds the order also detects that no order exists."
        ),
        invariant=(
            "Every vertex in the output comes after all of its predecessors, and "
            "remaining_in[v] counts the edges into v from vertices not yet dequeued; "
            "v joins the queue the moment that count reaches 0."
        ),
        complexity=C("O(V + E)", "O(V + E)", "O(V + E)", "O(V)"),
        use_when=(
            "Build and task ordering, course prerequisites, deriving an order from "
            "pairwise rules, detecting a dependency cycle without recursion."
        ),
        avoid_when=(
            "The graph is undirected or you need every possible order; and on a "
            "cyclic graph where you want the cycles themselves, use SCCs instead."
        ),
        pitfalls=[
            "Forgetting the final length check. If fewer than V vertices were output "
            "the graph has a cycle, and returning the partial list hides it.",
            "Calling graph.in_degree(v) for each vertex rescans every adjacency list "
            "and costs O(V * E). Count all in-degrees in one pass over the edges.",
            "Dequeuing with list.pop(0) makes each dequeue O(V). Read the queue "
            "through a head index, or use a real deque.",
            "With an edge list that repeats an edge (Alien Dictionary can), the "
            "in-degree count and the adjacency list must agree: count every copy or "
            "dedupe both, or a vertex is freed too early or never.",
            "A FIFO queue gives one valid order, not the lexicographically smallest. "
            "That needs a min-heap of ready vertices, at O((V + E) log V).",
        ],
        see_also=["directed_graph", "tarjan_scc", "queue", "min_heap"],
        interview=[
            "Course Schedule (LC 207) — cycle detection",
            "Course Schedule II (LC 210)",
            "Alien Dictionary (LC 269)",
            "Parallel Courses (LC 1136) — number of BFS layers",
            "Find All Possible Recipes from Given Supplies (LC 2115)",
        ],
    ),
    Topic(
        slug="tarjan_scc",
        name="Strongly connected components (Tarjan)",
        family="Structures / graphs",
        module="Non_Linear.graphs.directed.ordering",
        entry="tarjan_scc",
        mental_model=(
            "One DFS finds every strongly connected component. Each vertex gets a "
            "discovery number and a low-link: the earliest vertex still on the "
            "stack that its subtree can reach. A vertex whose low-link equals its "
            "own number cannot reach anything older, so it roots a component and "
            "everything above it on the stack belongs to that component."
        ),
        invariant=(
            "A vertex stays on the stack exactly until its component is complete; "
            "low[u] <= index[u], and low[u] == index[u] at finish means u is a root."
        ),
        complexity=C("O(V + E)", "O(V + E)", "O(V + E)", "O(V)"),
        use_when=(
            "Condensing a directed graph into a DAG of components, 2-SAT, finding "
            "cycles and mutually dependent groups, reachability between clusters."
        ),
        avoid_when=(
            "The graph is undirected (plain connected components are enough), or you "
            "only need to know whether a cycle exists (Kahn or DFS colouring is simpler)."
        ),
        pitfalls=[
            "Only edges to vertices still ON THE STACK update low. An edge into a "
            "finished component is a cross edge and must be ignored.",
            "Mixing up the two updates: a back edge uses index[v], a returning tree "
            "edge uses low[v]. Using low[v] for both still finds SCCs, but the "
            "same habit breaks bridge and articulation-point code.",
            "Recursive Tarjan overflows Python's default recursion limit of 1000 on "
            "a long path. Keep an explicit stack of (vertex, iterator) frames.",
            "A single vertex is a component even with no edges, and a self-loop does "
            "not make it bigger. 'Has a cycle' means an SCC of size > 1 or a self-loop.",
            "Components come out in REVERSE topological order of the condensation; "
            "reverse the list to process sources first.",
        ],
        see_also=["directed_graph", "kahn_topological_sort", "stack", "undirected_graph"],
        interview=[
            "Critical Connections in a Network (LC 1192) — the same low-link idea",
            "Find Eventual Safe States (LC 802)",
            "Longest Cycle in a Graph (LC 2360)",
            "Count Visited Nodes in a Directed Graph (LC 2876)",
            "Maximum Employees to Be Invited to a Meeting (LC 2127)",
        ],
    ),
    Topic(
        slug="bipartite",
        name="Bipartite check (two-colouring)",
        family="Structures / graphs",
        module="Non_Linear.graphs.undirected.bipartite",
        entry="two_coloring",
        mental_model=(
            "A graph is bipartite exactly when it has no odd cycle. BFS from any "
            "uncoloured vertex, give it colour 0 and each neighbour the opposite "
            "colour; colours are forced, so the first edge with matching ends "
            "proves an odd cycle. Repeat per component, because a disconnected "
            "graph is bipartite only if every piece is."
        ),
        invariant=(
            "Every coloured vertex differs in colour from every coloured neighbour "
            "examined so far, and each component's first vertex has colour 0."
        ),
        complexity=C("O(V + E)", "O(V + E)", "O(V + E)", "O(V)"),
        use_when=(
            "Splitting items into two conflict-free groups, matching problems, "
            "checking for odd cycles, scheduling with 'not together' constraints."
        ),
        avoid_when=(
            "You need three or more colours: k-colouring for k >= 3 is NP-hard, and "
            "this greedy propagation gives no answer there."
        ),
        pitfalls=[
            "Starting BFS only from vertex 0 misses every other component; loop over "
            "all vertices and start again at each uncoloured one.",
            "Skipping already-coloured neighbours without comparing colours misses "
            "the conflict. Every edge to a coloured vertex must be checked.",
            "A self-loop is an odd cycle of length 1 and makes the graph non-bipartite.",
            "Running it on a directed adjacency list checks the wrong thing: edges "
            "must be seen from both ends, so symmetrise first.",
        ],
        see_also=["undirected_graph", "disjoint_set", "queue", "traversals"],
        interview=[
            "Is Graph Bipartite? (LC 785)",
            "Possible Bipartition (LC 886)",
            "Divide Nodes Into the Maximum Number of Groups (LC 2493)",
        ],
    ),
]
