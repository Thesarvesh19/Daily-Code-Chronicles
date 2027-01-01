# 278. First Bad Version

**Difficulty:** Easy\
**Topic:** Binary Search, Interactive

## Problem Summary

You are managing a product with $n$ versions numbered from $1$ to $n$. Since each version is developed based on the previous one, once a version becomes bad, all subsequent versions are also bad.

You are given an API `isBadVersion(version)` that returns whether a given version is bad. The goal is to find the **first** bad version while minimizing the number of calls to the API.

## Approach: Binary Search

Because the versions are ordered sequentially (`[good, good, ..., good, bad, bad, ...]`), we can use **binary search** to cut the search space in half at each step instead of checking versions one by one.

1. Initialize two pointers: `left = 1` and `right = n`.
2. While `left < right`:
   * Calculate the midpoint: `mid = left + (right - left) // 2`.
   * Call `isBadVersion(mid)`:
     * If `True`, `mid` could be the first bad version, so narrow the search to the left half (including `mid`) by setting `right = mid`.
     * If `False`, all versions up to `mid` are good, so narrow the search to the right half by setting `left = mid + 1`.
3. When the loop terminates (`left == right`), return `left` as the first bad version.

## Solution (Python)

```python
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        
        while left < right:
            mid = left + (right - left) // 2
            
            if isBadVersion(mid):
                # mid could be the first bad version, so keep it in the search space
                right = mid
            else:
                # mid is good, so the first bad version must be after mid
                left = mid + 1
                
        return left
```

## Complexity Analysis

* **Time Complexity:** $O(\log n)$ — The search space is halved with each iteration.
* **Space Complexity:** $O(1)$ — Only constant extra space is used for the pointers.

## Example Walkthrough

Suppose $n = 5$ and the first bad version is $4$:

| Iteration | `left` | `right` | `mid` | `isBadVersion(mid)` | Action |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | 1 | 5 | 3 | `False` | `left = 4` |
| 2 | 4 | 5 | 4 | `True` | `right = 4` |
| End | 4 | 4 | — | — | Return `4` |
