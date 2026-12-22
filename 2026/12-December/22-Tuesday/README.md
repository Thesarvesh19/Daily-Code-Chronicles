# 3545. Minimum Deletions for At Most K Distinct Characters

## Problem
Given a string `s` and an integer `k`, return the minimum number of characters you need to delete so that the resulting string contains at most `k` distinct characters.

## Approach: Frequency Counting + Sorting

1. Count the frequency of each character using `Counter`.
2. Sort the frequencies in ascending order.
3. Calculate how many distinct characters need to be removed (`len(freq) - k`).
4. Delete all occurrences of the least frequent characters.
5. Return the total number of deletions.

## Python Solution

```python
from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        return sum(freq[:max(0, len(freq) - k)])
```

## Complexity Analysis

- **Time Complexity:** O(n + m log m)
- **Space Complexity:** O(m)

Where:
- `n` = length of the string.
- `m` = number of distinct characters.

## Key Concept

Frequency Counting, Hash Map, Sorting, Greedy Algorithm.
