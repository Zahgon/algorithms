
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Graph:

    adj: dict[str, dict[str, float]] = field(default_factory=dict)
    directed: bool = True

    @classmethod
    def unweighted(cls, adj: dict[str, list[str]], directed: bool = True) -> Graph:
        pass

    def nodes(self) -> set[str]:
        pass

    def add_edge(self, source: str, target: str, weight: float = 1) -> None:
        pass
