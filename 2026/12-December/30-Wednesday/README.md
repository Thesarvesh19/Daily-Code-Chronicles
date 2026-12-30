# 2053. Kth Distinct String in an Array

A **distinct string** is a string that is present only **once** in an array.

Given an array of strings `arr`, and an integer `k`, return the `kth` **distinct string** present in `arr`. If there are **fewer** than `k` distinct strings, return an **empty string** `""`.

Note that the strings are considered in the **order in which they appear** in the array.

---

## Approach

1. Count the frequency of each string in `arr` using a hash map (`collections.Counter`).
2. Iterate through the original array `arr` to preserve the order of appearance.
3. Each time a string with a frequency of `1` is encountered, decrement `k`.
4. When `k` reaches `0`, return that string. If fewer than `k` distinct strings exist, return `""`.

---

## Python Solution

```python
from collections import Counter


class Solution:

  def kthDistinct(self, arr: list[str], k: int) -> str:
    counts = Counter(arr)

    for s in arr:
      if counts[s] == 1:
        k -= 1
        if k == 0:
          return s

    return ""
