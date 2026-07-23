
from __future__ import annotations

from collections import deque


class Solution:

    def topological_sort(
        self, vertices: int, adj: list[list[int]]
    ) -> list[int]:
        """Return a topological ordering of the graph.

        Args:
            vertices: Number of vertices.
            adj: Adjacency list where adj[i] lists neighbours of vertex *i*.

        Returns:
            A list of vertices in topological order, or an empty list if a
            cycle is detected.

        Examples:
            >>> Solution().topological_sort(3, [[1], [2], []])
            [0, 1, 2]
        """
        in_degree = [0] * vertices
        for i in range(vertices):
            for neighbor in adj[i]:
                in_degree[neighbor] += 1

        queue = deque(
            [i for i in range(vertices) if in_degree[i] == 0]
        )
        topo_order: list[int] = []

        while queue:
            node = queue.popleft()
            topo_order.append(node)
            for neighbor in adj[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        if len(topo_order) != vertices:
            return []

        return topo_order
