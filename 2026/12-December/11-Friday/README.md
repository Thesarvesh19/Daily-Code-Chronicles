
# 3983. Subsequence After One Replacement

## Problem
You are given two strings `s` and `t`, consisting of lowercase English letters.

You may choose at most one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.

## Example 1

**Input:**
```text
s = "cat", t = "chat"
```

**Output:**
```text
true
```

**Explanation:**

Replace `s[1]` from `'a'` to `'h'`.

The resulting string is `"cht"`, which is a subsequence of `"chat"`.

## Example 2

**Input:**
```text
s = "plane", t = "apple"
```

**Output:**
```text
false
```

**Explanation:**

Even after replacing one character, it is impossible to make `s` a subsequence of `t`.

## Approach: Two Pointers (Greedy)

We use two pointers to track the progress of matching `s` with `t`.

- `without`: Number of characters matched without using a replacement.
- `with_replace`: Number of characters matched when one replacement is allowed.

### Algorithm

1. If the length of `s` is greater than the length of `t`, return `False`.
2. Initialize both pointers to `0`.
3. Traverse each character in `t`.
4. Match the next character normally using `with_replace`.
5. Use `max(with_replace, without + 1)` to account for the one allowed replacement.
6. Update `without` whenever the current characters match.
7. If `with_replace` reaches the length of `s`, return `True`.
8. Otherwise, return `False`.

## Python Solution

```python
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False

        without = 0
        with_replace = 0

        for ch in t:
            if with_replace < len(s) and s[with_replace] == ch:
                with_replace += 1

            with_replace = max(with_replace, without + 1)

            if without < len(s) and s[without] == ch:
                without += 1

            if with_replace >= len(s):
                return True

        return False
```

## Complexity Analysis

- **Time Complexity:** O(n + m), where n and m are the lengths of the two strings.
- **Space Complexity:** O(1), as only two pointers are used.

## Key Concepts

- Greedy Algorithm
- Two Pointers
- String Matching
- Subsequence

## Key Takeaway

The main idea is to maintain two matching states: one without replacement and another with at most one replacement. This allows us to find whether the required subsequence can be formed efficiently in a single traversal.

## LeetCode

[3983. Subsequence After One Replacement](https://leetcode.com/problems/subsequence-after-one-replacement/)
