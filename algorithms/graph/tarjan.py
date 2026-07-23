
from __future__ import annotations

from algorithms.graph.graph import DirectedGraph


class Tarjan:

    def __init__(self, dict_graph: dict[str, list[str]]) -> None:
        """Build the graph and compute all SCCs.

        Args:
            dict_graph: Adjacency dict ``{vertex: [neighbours]}``.
        """
        self.graph = DirectedGraph(dict_graph)
        self.index = 0
        self.stack: list = []

        for vertex in self.graph.nodes:
            vertex.index = None

        self.sccs: list[list] = []
        for vertex in self.graph.nodes:
            if vertex.index is None:
                self._strongconnect(vertex, self.sccs)

    def _strongconnect(self, vertex: object, sccs: list[list]) -> None:
        pass
