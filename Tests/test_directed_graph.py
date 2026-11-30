"""Tests for DirectedGraph. The drill grades `directed_graph` with this file."""

import pytest

from Non_Linear.graphs.directed.directed_graph import DirectedGraph


def graph_of(n, edges):
    graph = DirectedGraph(n)
    for u, v in edges:
        graph.add_edge(u, v)
    return graph


def items(array) -> list[int]:
    return [array.get(i) for i in range(len(array))]


def test_edges_are_one_way():
    graph = graph_of(3, [(0, 1), (1, 2)])
    assert graph.has_edge(0, 1) and not graph.has_edge(1, 0)
    assert sorted(graph.neighbors(1)) == [2]
    assert graph.out_degree(0) == 1 and graph.in_degree(0) == 0
    assert graph.in_degree(2) == 1
    assert graph.vertex_count() == 3 and graph.edge_count() == 2


def test_duplicate_edge_is_ignored_and_remove_works():
    graph = graph_of(2, [(0, 1), (0, 1)])
    assert graph.edge_count() == 1
    graph.remove_edge(0, 1)
    assert not graph.has_edge(0, 1)
    assert graph.edge_count() == 0


def test_vertex_bounds_are_checked():
    graph = DirectedGraph(2)
    with pytest.raises(ValueError):
        graph.add_edge(0, 2)
    with pytest.raises(ValueError):
        graph.dfs(5)


def test_traversals_reach_only_forward():
    graph = graph_of(4, [(0, 1), (1, 2), (3, 0)])
    assert sorted(items(graph.bfs(0))) == [0, 1, 2]
    assert items(graph.dfs(0))[0] == 0
    assert sorted(items(graph.dfs(0))) == [0, 1, 2]
    assert graph.has_path(3, 2)
    assert not graph.has_path(2, 0)


def test_dfs_goes_deep_before_wide():
    """
    0 -> 1 -> 3 and 0 -> 2. Depth-first reaches 3 (a grandchild) before 2 (a
    sibling of 1) whichever child it tries first; breadth-first never does.
    """
    order = items(graph_of(4, [(0, 1), (1, 3), (0, 2)]).dfs(0))
    assert order[0] == 0 and sorted(order) == [0, 1, 2, 3]
    assert order in ([0, 1, 3, 2], [0, 2, 1, 3])
    assert order.index(3) == order.index(1) + 1


def test_topological_sort_respects_every_edge():
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    order = graph_of(6, edges).topological_sort()
    position = {v: i for i, v in enumerate(order)}
    assert sorted(order) == list(range(6))
    assert all(position[u] < position[v] for u, v in edges)


def test_cycles():
    assert not graph_of(3, [(0, 1), (1, 2)]).has_cycle()
    assert graph_of(3, [(0, 1), (1, 2), (2, 0)]).has_cycle()
    assert graph_of(1, [(0, 0)]).has_cycle()
    with pytest.raises(ValueError):
        graph_of(2, [(0, 1), (1, 0)]).topological_sort()


def test_strongly_connected_components():
    graph = graph_of(6, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 3), (5, 5)])
    components = sorted(sorted(c) for c in graph.connected_components())
    assert components == [[0, 1, 2], [3, 4], [5]]


def test_transpose_and_clone_are_independent():
    graph = graph_of(3, [(0, 1), (1, 2)])
    reverse = graph.transpose()
    assert reverse.has_edge(1, 0) and reverse.has_edge(2, 1)
    assert not reverse.has_edge(0, 1)
    copy = graph.clone()
    copy.add_edge(2, 0)
    assert not graph.has_edge(2, 0)
    graph.clear()
    assert graph.edge_count() == 0
