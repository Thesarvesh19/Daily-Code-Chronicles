# 319. Bulb Switcher

- **Difficulty:** Medium
- **Language:** Python 3
- **Link:** [LeetCode 319](https://leetcode.com/problems/bulb-switcher/)

## Problem Summary

Given `n` bulbs initially off, you perform `n` rounds of toggling:
- Round `i` toggles every `i`-th bulb.
- Return the number of bulbs that remain **on** after `n` rounds.

## Approach

Each bulb at position `k` (`1 <= k <= n`) is toggled once for every positive divisor of `k`.
- Most numbers have divisors in pairs `(d, k / d)`, resulting in an even number of toggles (ends **off**).
- **Perfect squares** (`1, 4, 9, 16, ...`) have a repeated divisor (`sqrt(k)`), resulting in an odd number of toggles (ends **on**).

Therefore, the answer is simply the count of perfect squares less than or equal to `n`, which is `floor(sqrt(n))`. Using `math.isqrt(n)` avoids floating-point precision issues for large inputs.

## Solution

```python
import math


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)
