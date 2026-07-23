
from __future__ import annotations


def count_components(adjacency_list: list[list[int]], size: int) -> int:
    pass


def _dfs(
    source: int,
    visited: list[bool],
    adjacency_list: list[list[int]],
) -> None:
    """Mark all vertices reachable from *source* as visited.

    Args:
        source: Starting vertex.
        visited: Visited flags (modified in place).
        adjacency_list: Graph adjacency list.
    """
    visited[source] = True
    for child in adjacency_list[source]:
        if not visited[child]:
            _dfs(child, visited, adjacency_list)
