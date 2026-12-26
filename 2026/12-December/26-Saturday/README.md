# LeetCode 3842: Toggle Light Bulbs

A clean Python 3 solution for **LeetCode 3842 (Toggle Light Bulbs)** using toggle-parity simulation.

## Problem Summary

Given an array `bulbs` representing a sequence of light-bulb toggles (where every bulb starts off), return a list of bulbs that remain **on** after all toggles, sorted in ascending order.

## Approach

- Every bulb starts in the `off` (`0`) state.
- Toggling a bulb flips its state (`0 -> 1` or `1 -> 0`), so a bulb is `on` at the end if and only if it appears an **odd** number of times in `bulbs`.
- Using a fixed-size state array of length `101` (for bulb IDs `1..100`), XORing `state[bulb] ^= 1` tracks each bulb's parity in place.
- Collecting indices where `is_on` is truthy produces the final result in ascending order.

## Python 3 Solution

```python
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [0] * 101

        for bulb in bulbs:
            state[bulb] ^= 1

        return [i for i, is_on in enumerate(state) if is_on]
