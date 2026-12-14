# LeetCode 2088 – Count Fertile Pyramids in a Land

## Problem
Given a binary matrix `grid`, where:
- `1` represents fertile land.
- `0` represents barren land.

Count the number of possible fertile pyramids and inverse fertile pyramids in the grid.

A valid pyramid must have at least two rows.

## Approach
**Dynamic Programming (DP)**

The solution uses Dynamic Programming to count both normal and inverted pyramids efficiently.

### Logic
1. Traverse the grid from bottom to top.
2. For every fertile cell (`1`), check its three supporting cells in the next row.
3. Calculate the maximum possible pyramid height using the minimum of the three neighboring DP values.
4. Add `dp[i][j] - 1` to the answer to count all valid pyramids.
5. Reverse the grid to count inverse pyramids using the same logic.

## Python Solution

```python
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(grid):
            dp = [row[:] for row in grid]
            ans = 0

            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        dp[i][j] = 1 + min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )
                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])
```

## Complexity Analysis

- **Time Complexity:** O(m × n)
- **Space Complexity:** O(m × n)

Where `m` represents the number of rows and `n` represents the number of columns.

## Key Concepts
- Dynamic Programming
- Matrix Traversal
- 2D Arrays
- Grid Manipulation

## LeetCode
[Problem 2088 – Count Fertile Pyramids in a Land](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/)
