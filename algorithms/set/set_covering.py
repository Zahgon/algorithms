
from __future__ import annotations

from itertools import chain, combinations


def _powerset(iterable: list[str]) -> chain[tuple[str, ...]]:
    pass


def optimal_set_cover(
    universe: set[int],
    subsets: dict[str, set[int]],
    costs: dict[str, int],
) -> tuple[str, ...] | None:
    pass


def greedy_set_cover(
    universe: set[int],
    subsets: dict[str, set[int]],
    costs: dict[str, int],
) -> list[str] | None:
    pass
