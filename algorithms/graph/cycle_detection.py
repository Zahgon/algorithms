
from __future__ import annotations

from enum import Enum


class TraversalState(Enum):

    WHITE = 0
    GRAY = 1
    BLACK = 2


def is_in_cycle(
    graph: dict[str, list[str]],
    traversal_states: dict[str, TraversalState],
    vertex: str,
) -> bool:
    pass


def contains_cycle(graph: dict[str, list[str]]) -> bool:
    pass
