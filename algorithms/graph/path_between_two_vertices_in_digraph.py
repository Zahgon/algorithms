
from __future__ import annotations

from collections import defaultdict


class Graph:

    def __init__(self, vertex_count: int) -> None:
        """Create a graph with *vertex_count* vertices.

        Args:
            vertex_count: Number of vertices.
        """
        self.vertex_count = vertex_count
        self.graph: dict[int, list[int]] = defaultdict(list)
        self.has_path = False

    def add_edge(self, source: int, target: int) -> None:
        pass

    def _dfs(self, source: int, target: int) -> None:
        """Run DFS to determine reachability.

        Args:
            source: Source vertex.
            target: Target vertex.
        """
        visited = [False] * self.vertex_count
        self._dfs_util(visited, source, target)

    def _dfs_util(self, visited: list[bool], source: int, target: int) -> None:
        """Recursive DFS helper.

        Args:
            visited: Visited flags.
            source: Current vertex.
            target: Destination vertex.
        """
        visited[source] = True
        for i in self.graph[source]:
            if target in self.graph[source]:
                self.has_path = True
                return
            if not visited[i]:
                self._dfs_util(visited, source, i)

    def is_reachable(self, source: int, target: int) -> bool:
        pass
