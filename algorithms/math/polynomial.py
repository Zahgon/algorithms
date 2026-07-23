
from __future__ import annotations

from collections.abc import Iterable
from fractions import Fraction
from functools import reduce
from numbers import Rational


class Monomial:

    def __init__(
        self, variables: dict[int, int], coeff: int | float | Fraction | None = None
    ) -> None:
        """Create a monomial with the given variables and coefficient.

        Args:
            variables: Dictionary mapping variable indices to their powers.
            coeff: The coefficient (defaults to 0 if empty, 1 otherwise).

        Examples:
            >>> Monomial({1: 1})  # (a_1)^1
            >>> Monomial({1: 3, 2: 2}, 12)  # 12(a_1)^3(a_2)^2
        """
        self.variables = dict()

        if coeff is None:
            coeff = Fraction(0, 1) if len(variables) == 0 else Fraction(1, 1)
        elif coeff == 0:
            self.coeff = Fraction(0, 1)
            return

        if len(variables) == 0:
            self.coeff = Monomial._rationalize_if_possible(coeff)
            return

        for i in variables:
            if variables[i] != 0:
                self.variables[i] = variables[i]
        self.coeff = Monomial._rationalize_if_possible(coeff)

    @staticmethod
    def _rationalize_if_possible(
        num: int | float | Fraction,
    ) -> Fraction | float:
        pass

    def equal_upto_scalar(self, other: object) -> bool:
        pass

    def __add__(self, other: int | float | Fraction) -> Monomial:
        """Add two monomials or a monomial with a scalar.

        Args:
            other: A Monomial, int, float, or Fraction to add.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If monomials have different variables.
        """
        if isinstance(other, (int, float, Fraction)):
            return self.__add__(Monomial({}, Monomial._rationalize_if_possible(other)))

        if not isinstance(other, Monomial):
            raise ValueError("Can only add monomials, ints, floats, or Fractions.")

        if self.variables == other.variables:
            mono = {i: self.variables[i] for i in self.variables}
            return Monomial(
                mono, Monomial._rationalize_if_possible(self.coeff + other.coeff)
            ).clean()

        raise ValueError(
            f"Cannot add {str(other)} to {self.__str__()} "
            "because they don't have same variables."
        )

    def __eq__(self, other: object) -> bool:
        """Check equality of two monomials.

        Args:
            other: Another Monomial to compare.

        Returns:
            True if both monomials are equal.
        """
        if not isinstance(other, Monomial):
            return NotImplemented
        return self.equal_upto_scalar(other) and self.coeff == other.coeff

    def __mul__(self, other: int | float | Fraction) -> Monomial:
        """Multiply two monomials or a monomial with a scalar.

        Args:
            other: A Monomial, int, float, or Fraction to multiply.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (float, int, Fraction)):
            mono = {i: self.variables[i] for i in self.variables}
            return Monomial(
                mono, Monomial._rationalize_if_possible(self.coeff * other)
            ).clean()

        if not isinstance(other, Monomial):
            raise ValueError("Can only multiply monomials, ints, floats, or Fractions.")
        else:
            mono = {i: self.variables[i] for i in self.variables}
            for i in other.variables:
                if i in mono:
                    mono[i] += other.variables[i]
                else:
                    mono[i] = other.variables[i]

            temp = dict()
            for k in mono:
                if mono[k] != 0:
                    temp[k] = mono[k]

            return Monomial(
                temp, Monomial._rationalize_if_possible(self.coeff * other.coeff)
            ).clean()

    def inverse(self) -> Monomial:
        pass

    def __truediv__(self, other: int | float | Fraction) -> Monomial:
        """Divide this monomial by another monomial or scalar.

        Args:
            other: A Monomial, int, float, or Fraction divisor.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If dividing by zero.
        """
        if isinstance(other, (int, float, Fraction)):
            mono = {i: self.variables[i] for i in self.variables}
            if other == 0:
                raise ValueError("Cannot divide by 0.")
            return Monomial(
                mono, Monomial._rationalize_if_possible(self.coeff / other)
            ).clean()

        o = other.inverse()
        return self.__mul__(o)

    def __floordiv__(self, other: int | float | Fraction) -> Monomial:
        """Floor division (same as true division for monomials).

        Args:
            other: A Monomial, int, float, or Fraction divisor.

        Returns:
            The resulting Monomial.
        """
        return self.__truediv__(other)

    def clone(self) -> Monomial:
        pass

    def clean(self) -> Monomial:
        pass

    def __sub__(self, other: int | float | Fraction) -> Monomial:
        """Subtract a value from this monomial.

        Args:
            other: A Monomial, int, float, or Fraction to subtract.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If monomials have different variables.
        """
        if isinstance(other, (int, float, Fraction)):
            mono = {
                i: self.variables[i] for i in self.variables if self.variables[i] != 0
            }
            if len(mono) != 0:
                raise ValueError("Can only subtract like monomials.")
            other_term = Monomial(mono, Monomial._rationalize_if_possible(other))
            return self.__sub__(other_term)
        if not isinstance(other, Monomial):
            raise ValueError("Can only subtract monomials")
        return self.__add__(other.__mul__(Fraction(-1, 1)))

    def __hash__(self) -> int:
        """Hash based on the underlying variables.

        Returns:
            An integer hash value.
        """
        arr = []
        for i in sorted(self.variables):
            if self.variables[i] > 0:
                for _ in range(self.variables[i]):
                    arr.append(i)
        return hash(tuple(arr))

    def all_variables(self) -> set:
        pass

    def substitute(
        self,
        substitutions: int | float | Fraction | dict[int, int | float | Fraction],
    ) -> Fraction:
        pass

    def __str__(self) -> str:
        """Get a string representation of the monomial.

        Returns:
            A human-readable string.
        """
        if len(self.variables) == 0:
            return str(self.coeff)

        result = str(self.coeff)
        result += "("
        for i in self.variables:
            temp = f"a_{str(i)}"
            if self.variables[i] > 1:
                temp = "(" + temp + f")**{self.variables[i]}"
            elif self.variables[i] < 0:
                temp = "(" + temp + f")**(-{-self.variables[i]})"
            elif self.variables[i] == 0:
                continue
            else:
                temp = "(" + temp + ")"
            result += temp
        return result + ")"


class Polynomial:

    def __init__(
        self, monomials: Iterable[int | float | Fraction | Monomial]
    ) -> None:
        """Create a polynomial from an iterable of monomials or scalars.

        Args:
            monomials: An iterable of Monomial, int, float, or Fraction values.

        Raises:
            ValueError: If an element is not a valid type.
        """
        self.monomials: set = set()
        for m in monomials:
            if any(map(lambda x: isinstance(m, x), [int, float, Fraction])):
                self.monomials |= {Monomial({}, m)}
            elif isinstance(m, Monomial):
                self.monomials |= {m}
            else:
                raise ValueError(
                    "Iterable should have monomials, int, float, or Fraction."
                )
        self.monomials -= {Monomial({}, 0)}

    @staticmethod
    def _rationalize_if_possible(
        num: int | float | Fraction,
    ) -> Fraction | float:
        pass

    def __add__(self, other: int | float | Fraction | Monomial) -> Polynomial:
        """Add a polynomial, monomial, or scalar to this polynomial.

        Args:
            other: Value to add.

        Returns:
            The resulting Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (int, float, Fraction)):
            return self.__add__(
                Monomial({}, Polynomial._rationalize_if_possible(other))
            )
        elif isinstance(other, Monomial):
            monos = {m.clone() for m in self.monomials}

            for _own_monos in monos:
                if _own_monos.equal_upto_scalar(other):
                    scalar = _own_monos.coeff
                    monos -= {_own_monos}
                    temp_variables = {i: other.variables[i] for i in other.variables}
                    monos |= {
                        Monomial(
                            temp_variables,
                            Polynomial._rationalize_if_possible(scalar + other.coeff),
                        )
                    }
                    return Polynomial([z for z in monos])

            monos |= {other.clone()}
            return Polynomial([z for z in monos])
        elif isinstance(other, Polynomial):
            temp = list(z for z in {m.clone() for m in self.all_monomials()})

            p = Polynomial(temp)
            for o in other.all_monomials():
                p = p.__add__(o.clone())
            return p
        else:
            raise ValueError(
                "Can only add int, float, Fraction, Monomials, "
                "or Polynomials to Polynomials."
            )

    def __sub__(self, other: int | float | Fraction | Monomial) -> Polynomial:
        """Subtract a polynomial, monomial, or scalar from this polynomial.

        Args:
            other: Value to subtract.

        Returns:
            The resulting Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (int, float, Fraction)):
            return self.__sub__(
                Monomial({}, Polynomial._rationalize_if_possible(other))
            )
        elif isinstance(other, Monomial):
            monos = {m.clone() for m in self.all_monomials()}
            for _own_monos in monos:
                if _own_monos.equal_upto_scalar(other):
                    scalar = _own_monos.coeff
                    monos -= {_own_monos}
                    temp_variables = {i: other.variables[i] for i in other.variables}
                    monos |= {
                        Monomial(
                            temp_variables,
                            Polynomial._rationalize_if_possible(scalar - other.coeff),
                        )
                    }
                    return Polynomial([z for z in monos])

            to_insert = other.clone()
            to_insert.coeff *= -1

            monos |= {to_insert}
            return Polynomial([z for z in monos])

        elif isinstance(other, Polynomial):
            p = Polynomial(list(z for z in {m.clone() for m in self.all_monomials()}))
            for o in other.all_monomials():
                p = p.__sub__(o.clone())
            return p

        else:
            raise ValueError(
                "Can only subtract int, float, Fraction, "
                "Monomials, or Polynomials from Polynomials."
            )

    def __mul__(self, other: int | float | Fraction | Monomial) -> Polynomial:
        """Multiply this polynomial by another polynomial, monomial, or scalar.

        Args:
            other: Value to multiply by.

        Returns:
            The resulting Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (int, float, Fraction, Monomial)):
            result = Polynomial([])
            monos = {m.clone() for m in self.all_monomials()}
            for m in monos:
                result = result.__add__(m.clone() * other)
            return result
        elif isinstance(other, Polynomial):
            temp_self = {m.clone() for m in self.all_monomials()}
            temp_other = {m.clone() for m in other.all_monomials()}

            result = Polynomial([])

            for i in temp_self:
                for j in temp_other:
                    result = result.__add__(i * j)

            return result
        else:
            raise ValueError(
                "Can only multiple int, float, Fraction, "
                "Monomials, or Polynomials with Polynomials."
            )

    def __floordiv__(self, other: int | float | Fraction | Monomial) -> Polynomial:
        """Floor division (same as true division for polynomials).

        Args:
            other: Divisor value.

        Returns:
            The resulting Polynomial.
        """
        return self.__truediv__(other)

    def __truediv__(self, other: int | float | Fraction | Monomial) -> Polynomial:
        """Divide this polynomial by another value.

        Args:
            other: Divisor (int, float, Fraction, Monomial, or Polynomial).

        Returns:
            The quotient Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (int, float, Fraction)):
            return self.__truediv__(Monomial({}, other))
        elif isinstance(other, Monomial):
            poly_temp = reduce(
                lambda acc, val: acc + val,
                map(lambda x: x / other, [z for z in self.all_monomials()]),
                Polynomial([Monomial({}, 0)]),
            )
            return poly_temp
        elif isinstance(other, Polynomial):
            quotient, remainder = self.poly_long_division(other)
            return quotient

        raise ValueError(
            "Can only divide a polynomial by an int, float, "
            "Fraction, Monomial, or Polynomial."
        )

    def clone(self) -> Polynomial:
        pass

    def variables(self) -> set:
        pass

    def all_monomials(self) -> Iterable[Monomial]:
        pass

    def __eq__(self, other: object) -> bool:
        """Check equality of two polynomials.

        Args:
            other: Another Polynomial, Monomial, or scalar.

        Returns:
            True if both represent the same polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (int, float, Fraction)):
            other_poly = Polynomial([Monomial({}, other)])
            return self.__eq__(other_poly)
        elif isinstance(other, Monomial):
            return self.__eq__(Polynomial([other]))
        elif isinstance(other, Polynomial):
            return self.all_monomials() == other.all_monomials()
        else:
            raise ValueError(
                "Can only compare a polynomial with an int, "
                "float, Fraction, Monomial, or another Polynomial."
            )

    def subs(
        self,
        substitutions: int | float | Fraction | dict[int, int | float | Fraction],
    ) -> int | float | Fraction:
        pass

    def __str__(self) -> str:
        """Get a formatted string representation of the polynomial.

        Returns:
            A human-readable string.
        """
        sorted_monos = sorted(
            self.all_monomials(),
            key=lambda m: sorted(m.variables.items(), reverse=True),
            reverse=True,
        )
        return " + ".join(str(m) for m in sorted_monos if m.coeff != Fraction(0, 1))

    def poly_long_division(self, other: Polynomial) -> tuple[Polynomial, Polynomial]:
        pass
