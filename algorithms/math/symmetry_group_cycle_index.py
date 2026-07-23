
from __future__ import annotations

from fractions import Fraction

from algorithms.math.gcd import lcm
from algorithms.math.polynomial import Monomial, Polynomial


def cycle_product(m1: Monomial, m2: Monomial) -> Monomial:
    pass


def cycle_product_for_two_polynomials(
    p1: Polynomial, p2: Polynomial, q: float | int | Fraction
) -> float | int | Fraction:
    pass


def _cycle_index_sym_helper(n: int, memo: dict[int, Polynomial]) -> Polynomial:
    pass


def get_cycle_index_sym(n: int) -> Polynomial:
    pass
