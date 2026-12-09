
# 2301. Match Substring After Replacement

## Problem Description

You are given two strings `s` and `sub`, and a 2D character array `mappings` where `mappings[i] = [old, new]` indicates that you can replace the character `old` with the character `new`.

You can perform multiple replacements on the characters of `s`.

Return `true` if it is possible to make `sub` a substring of `s` after applying the replacements. Otherwise, return `false`.

## Approach: Floyd-Warshall Algorithm

1. Create a 26 x 26 boolean matrix to represent character conversions.
2. Mark each character as reachable from itself.
3. Add all given character mappings to the matrix.
4. Apply Floyd-Warshall to find all possible direct and indirect conversions.
5. Check every possible substring of `s` having the same length as `sub`.
6. Verify whether each character can be converted into its corresponding character in `sub`.
7. If any substring matches completely, return `True`. Otherwise, return `False`.

## Python Solution

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)

        if m > n:
            return False

        reachable = [[False] * 26 for _ in range(26)]

        for i in range(26):
            reachable[i][i] = True

        for a, b in mappings:
            reachable[ord(a) - ord('a')][ord(b) - ord('a')] = True

        # Floyd-Warshall Algorithm
        for k in range(26):
            for i in range(26):
                for j in range(26):
                    if reachable[i][k] and reachable[k][j]:
                        reachable[i][j] = True

        # Check every possible substring
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                x = ord(s[i + j]) - ord('a')
                y = ord(sub[j]) - ord('a')

                if not reachable[x][y]:
                    match = False
                    break

            if match:
                return True

        return False

## Complexity Analysis

Let:
- n = Length of string s
- m = Length of string sub

Time Complexity:
O(26^3 + (n - m + 1) * m)

Space Complexity:
O(26^2)

## Key Concepts

- Floyd-Warshall Algorithm
- Graph Reachability
- Transitive Closure
- String Matching
- Character Mapping

## LeetCode

https://leetcode.com/problems/match-substring-after-replacement/
