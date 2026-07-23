
from __future__ import annotations


def num_islands(grid: list[list[int]]) -> int:
    pass


def _dfs(grid: list[list[int]], i: int, j: int) -> None:
    """Flood-fill from (i, j), marking visited cells as 0.

    Args:
        grid: The grid (modified in place).
        i: Row index.
        j: Column index.
    """
    if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
        return
    if grid[i][j] != 1:
        return
    grid[i][j] = 0
    _dfs(grid, i + 1, j)
    _dfs(grid, i - 1, j)
    _dfs(grid, i, j + 1)
    _dfs(grid, i, j - 1)
