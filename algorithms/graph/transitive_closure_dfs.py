
from __future__ import annotations


class Graph:

    def __init__(self, vertices: int) -> None:
        """Create a graph with *vertices* vertices.

        Args:
            vertices: Number of vertices.
        """
        self.vertex_count = vertices
        self.graph: dict[int, list[int]] = {}
        self.closure = [[0 for _ in range(vertices)] for _ in range(vertices)]

    def add_edge(self, source: int, target: int) -> None:
        pass

    def _dfs_util(self, source: int, target: int) -> None:
        """Recursive DFS marking reachability from *source* through *target*.

        Args:
            source: Origin vertex.
            target: Current vertex being explored.
        """
        self.closure[source][target] = 1

        for adjacent in self.graph[target]:
            if self.closure[source][adjacent] == 0:
                self._dfs_util(source, adjacent)

    def transitive_closure(self) -> list[list[int]]:
        pass
