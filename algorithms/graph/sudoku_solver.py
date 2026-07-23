
from __future__ import annotations


class Sudoku:

    def __init__(
        self,
        board: list[list[str]],
        row: int,
        col: int,
    ) -> None:
        """Initialise the solver with the given board.

        Args:
            board: 2D list of digits or '.' for empty cells.
            row: Number of rows.
            col: Number of columns.
        """
        self.board = board
        self.row = row
        self.col = col
        self.val = self._possible_values()

    def _possible_values(self) -> dict[tuple[int, int], list[str]]:
        pass

    def solve(self) -> bool:
        """Attempt to solve the board in place.

        Returns:
            True if a solution was found.
        """
        if len(self.val) == 0:
            return True
        kee = min(self.val.keys(), key=lambda x: len(self.val[x]))
        nums = self.val[kee]
        for n in nums:
            update: dict[tuple[int, int], str | list[str]] = {kee: self.val[kee]}
            if self._valid_one(n, kee, update) and self.solve():
                    return True
            self._undo(kee, update)
        return False

    def _valid_one(
        self,
        n: str,
        kee: tuple[int, int],
        update: dict[tuple[int, int], str | list[str]],
    ) -> bool:
        """Place digit *n* at *kee* and propagate constraints.

        Args:
            n: Digit to place.
            kee: (row, col) coordinate.
            update: Undo log (modified in place).

        Returns:
            True if placement is valid.
        """
        self.board[kee[0]][kee[1]] = n
        del self.val[kee]
        i, j = kee
        for ind in list(self.val.keys()):
            if n in self.val[ind] and (
                ind[0] == i
                or ind[1] == j
                or (ind[0] / 3, ind[1] / 3) == (i / 3, j / 3)
            ):
                    update[ind] = n
                    self.val[ind].remove(n)
                    if len(self.val[ind]) == 0:
                        return False
        return True

    def _undo(
        self,
        kee: tuple[int, int],
        update: dict[tuple[int, int], str | list[str]],
    ) -> None:
        """Revert the placement at *kee* using *update*.

        Args:
            kee: (row, col) coordinate.
            update: Undo log.
        """
        self.board[kee[0]][kee[1]] = "."
        for k in update:
            if k not in self.val:
                self.val[k] = update[k]
            else:
                self.val[k].append(update[k])

    def __str__(self) -> str:
        """Return a string representation of the board.

        Returns:
            Formatted board string.
        """
        resp = ""
        for i in range(self.row):
            for j in range(self.col):
                resp += f" {self.board[i][j]} "
            resp += "\n"
        return resp
