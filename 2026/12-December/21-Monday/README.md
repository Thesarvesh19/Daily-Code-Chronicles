# LeetCode 2060 - Check if an Original String Exists Given Two Encoded Strings

## Problem
Given two encoded strings `s1` and `s2`, determine whether there exists an original string that could produce both encoded strings.

Digits in the encoded strings represent the length of a substring, where consecutive digits can form different numbers.

## Approach
- Use Depth-First Search (DFS) with Memoization.
- Maintain three states:
  - `i`: Current index in `s1`.
  - `j`: Current index in `s2`.
  - `diff`: Difference between the number of unmatched characters represented by both strings.
- Process numeric sequences by considering all possible combinations of up to three consecutive digits.
- Match alphabetic characters when the difference becomes zero.
- Use `@lru_cache(None)` to avoid recalculating previously visited states.

## Python Solution

```python
from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            if diff > 0 and j < m and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    return True

            if diff < 0 and i < n and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    return True

            if diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        if dfs(i + 1, j + 1, 0):
                            return True

            return False

        return dfs(0, 0, 0)
