# LeetCode 1796 — Second Largest Digit in a String

Given an alphanumeric string `s`, return the **second largest** numerical digit that appears in `s`, or `-1` if it does not exist. Only distinct digits are considered.

## Approach

Track the two largest distinct digits seen so far in a single pass:

1. Initialize `first = -1` and `second = -1`.
2. Iterate through each character in `s`.
3. If the character is a digit, convert it to `d` (`0–9`).
   - If `d > first`, shift `second = first` and set `first = d`.
   - Else if `second < d < first`, set `second = d`.
4. Return `second`.

## Complexity

- **Time Complexity:** $O(n)$, where $n$ is the length of `s`.
- **Space Complexity:** $O(1)$.

## Implementations

### Python

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for c in s:
            if c.isdigit():
                d = int(c)
                if d > first:
                    first, second = d, first
                elif second < d < first:
                    second = d
        return second
