
from __future__ import annotations

from typing import Any


def find_path(
    graph: dict[Any, list[Any]],
    start: Any,
    end: Any,
    path: list[Any] | None = None,
) -> list[Any] | None:
    """Find a path between *start* and *end* using backtracking.

    Args:
        graph: Adjacency list.
        start: Source node.
        end: Target node.
        path: Accumulated path (internal use).

    Returns:
        A list representing the path, or None if no path exists.

    Examples:
        >>> find_path({'A': ['B'], 'B': ['C'], 'C': []}, 'A', 'C')
        ['A', 'B', 'C']
    """
    if path is None:
        path = []
    path = path + [start]
    if start == end:
        return path
    if start not in graph:
        return None
    for node in graph[start]:
        if node not in path:
            newpath = find_path(graph, node, end, path)
            return newpath
    return None


def find_all_path(
    graph: dict[Any, list[Any]],
    start: Any,
    end: Any,
    path: list[Any] | None = None,
) -> list[list[Any]]:
    pass


def find_shortest_path(
    graph: dict[Any, list[Any]],
    start: Any,
    end: Any,
    path: list[Any] | None = None,
) -> list[Any] | None:
    pass
