# 3446. Sort Matrix by Diagonals (Medium)
# https://leetcode.com/problems/sort-matrix-by-diagonals/

# You are given an n x n square matrix of integers grid. Return the matrix such that:
#
# 	- The diagonals in the bottom-left triangle (including the middle diagonal) are sorted in non-increasing order.
# 	- The diagonals in the top-right triangle are sorted in non-decreasing order.
#
#
# Example 1:
#
# Input: grid = [[1,7,3],[9,8,2],[4,5,6]]
#
# Output: [[8,2,3],[9,6,7],[4,5,1]]
#
# Explanation:
#
# The diagonals with a black arrow (bottom-left triangle) should be sorted in non-increasing order:
#
# 	- [1, 8, 6] becomes [8, 6, 1].
# 	- [9, 5] and [4] remain unchanged.
#
# The diagonals with a blue arrow (top-right triangle) should be sorted in non-decreasing order:
#
# 	- [7, 2] becomes [2, 7].
# 	- [3] remains unchanged.
#
# Example 2:
#
# Input: grid = [[0,1],[1,2]]
#
# Output: [[2,1],[1,0]]
#
# Explanation:
#
# The diagonals with a black arrow must be non-increasing, so [0, 2] is changed to [2, 0]. The other diagonals are already in the correct order.
#
# Example 3:
#
# Input: grid = [[1]]
#
# Output: [[1]]
#
# Explanation:
#
# Diagonals with exactly one element are already in order, so no changes are needed.
#
#
# Constraints:
#
# 	- grid.length == grid[i].length == n
# 	- 1 <= n <= 10
# 	- -10^5 <= grid[i][j] <= 10^5


# cells on the same diagonal have the same (i - j)
# i - j >= 0 -> bottom-left triangle (incl. middle) -> descending
# i - j < 0  -> top-right triangle -> ascending


# BRUTE FORCE APPROACH
# for every diagonal, bubble sort it directly inside the grid
# by swapping neighbouring cells along the diagonal
# TC: O(n^3) (n diagonals, each bubble sort O(n^2)), SC: O(1)

def sortMatrixBrute(grid):
    n = len(grid)
    # each diagonal starts at (r, 0) for bottom-left or (0, c) for top-right
    starts = [(r, 0) for r in range(n)] + [(0, c) for c in range(1, n)]
    for r, c in starts:
        length = n - max(r, c)
        descending = r - c >= 0
        for p in range(length):
            for q in range(length - 1 - p):
                a = grid[r + q][c + q]
                b = grid[r + q + 1][c + q + 1]
                if (descending and a < b) or (not descending and a > b):
                    grid[r + q][c + q], grid[r + q + 1][c + q + 1] = b, a
    return grid


# OPTIMAL APPROACH
# group all values by (i - j), sort each group once with the built-in sort,
# then write them back walking the diagonals in the same order
# TC: O(n^2 log n), SC: O(n^2) for the groups

def sortMatrix(grid):
    n = len(grid)
    diags = {}
    for i in range(n):
        for j in range(n):
            diags.setdefault(i - j, []).append(grid[i][j])

    for d in diags:
        diags[d].sort(reverse=(d >= 0))

    idx = {d: 0 for d in diags}
    for i in range(n):
        for j in range(n):
            d = i - j
            grid[i][j] = diags[d][idx[d]]
            idx[d] += 1
    return grid


print(sortMatrixBrute([[1, 7, 3], [9, 8, 2], [4, 5, 6]]))  # [[8,2,3],[9,6,7],[4,5,1]]
print(sortMatrixBrute([[0, 1], [1, 2]]))  # [[2,1],[1,0]]
print(sortMatrixBrute([[1]]))  # [[1]]
print(sortMatrix([[1, 7, 3], [9, 8, 2], [4, 5, 6]]))  # [[8,2,3],[9,6,7],[4,5,1]]
print(sortMatrix([[0, 1], [1, 2]]))  # [[2,1],[1,0]]
print(sortMatrix([[1]]))  # [[1]]
