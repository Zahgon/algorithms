
from __future__ import annotations

import fractions


def invert_matrix(
    matrix: list[list[int | float]],
) -> list[list[int | float | fractions.Fraction]]:
    pass


def get_determinant(matrix: list[list[int | float]]) -> int | float:
    pass


def _get_matrix_of_minors(
    matrix: list[list[int | float]],
) -> list[list[int | float]]:
    pass


def _get_minor(
    matrix: list[list[int | float]], row: int, col: int
) -> list[list[int | float]]:
    pass


def _transpose_and_multiply(
    matrix: list[list[int | float]],
    multiplier: int | float | fractions.Fraction = 1,
) -> list[list[int | float | fractions.Fraction]]:
    pass


def _array_is_matrix(matrix: list[list]) -> bool:
    pass
