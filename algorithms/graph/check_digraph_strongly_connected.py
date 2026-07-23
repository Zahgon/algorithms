
from __future__ import annotations

from collections import defaultdict


class Graph:

    def __init__(self, vertex_count: int) -> None:
        """Create a new graph with *vertex_count* vertices.

        Args:
            vertex_count: Number of vertices (labelled 0 .. vertex_count-1).
        """
        self.vertex_count = vertex_count
        self.graph: dict[int, list[int]] = defaultdict(list)

    def add_edge(self, source: int, target: int) -> None:
        pass

    def dfs(self) -> bool:
        pass

    def _dfs_util(self, source: int, visited: list[bool]) -> None:
        """Recursive DFS helper.

        Args:
            source: Current vertex.
            visited: Visited flags (modified in place).
        """
        visited[source] = True
        for adjacent in self.graph[source]:
            if not visited[adjacent]:
                self._dfs_util(adjacent, visited)

    def reverse_graph(self) -> Graph:
        pass

    def is_strongly_connected(self) -> bool:
        pass
