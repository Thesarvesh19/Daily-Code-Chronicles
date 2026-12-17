
# 3872. Longest Arithmetic Sequence After Changing at Most One Element

## Problem Description

You are given an integer array `nums`.

You can change at most one element in the array to any integer.

Return the maximum length of a contiguous arithmetic subarray that can be obtained after performing at most one change.

An arithmetic subarray is a contiguous sequence in which the difference between every pair of consecutive elements is the same.

---

## Approach: Prefix and Suffix Dynamic Programming

We use prefix and suffix DP arrays to efficiently calculate the longest arithmetic subarray.

### Steps

1. Calculate the difference between every pair of adjacent elements.
2. Create a prefix array `f`, where `f[i]` represents the longest arithmetic subarray ending at index `i`.
3. Create a suffix array `g`, where `g[i]` represents the longest arithmetic subarray starting at index `i`.
4. Consider replacing each element.
5. Check whether the left and right portions can be connected using a suitable replacement value.
6. Update the maximum answer.

---

## Java Solution

```java
import java.util.Arrays;

class Solution {
    public int longestArithmetic(int[] nums) {
        int n = nums.length;

        int[] d = new int[n];

        // Calculate adjacent differences
        for (int i = 1; i < n; i++) {
            d[i] = nums[i] - nums[i - 1];
        }

        int[] f = new int[n];
        int[] g = new int[n];

        Arrays.fill(f, 2);
        Arrays.fill(g, 2);

        f[0] = 1;
        g[n - 1] = 1;

        // Longest arithmetic subarray ending at i
        for (int i = 2; i < n; i++) {
            if (d[i] == d[i - 1]) {
                f[i] = f[i - 1] + 1;
            }
        }

        // Longest arithmetic subarray starting at i
        for (int i = n - 3; i >= 0; i--) {
            if (d[i + 1] == d[i + 2]) {
                g[i] = g[i + 1] + 1;
            }
        }

        int ans = 3;

        // Try replacing each element
        for (int i = 0; i < n; i++) {

            ans = Math.max(ans, Math.max(f[i], g[i]));

            // Extend from the left
            if (i > 0) {
                ans = Math.max(ans, f[i - 1] + 1);
            }

            // Extend from the right
            if (i + 1 < n) {
                ans = Math.max(ans, g[i + 1] + 1);
            }

            // Connect both sides
            if (i > 0 && i < n - 1) {
                int diff = nums[i + 1] - nums[i - 1];

                if (diff % 2 == 0) {
                    diff /= 2;

                    int k = 3;

                    if (i > 1 && diff == d[i - 1]) {
                        k += f[i - 1] - 1;
                    }

                    if (i < n - 2 && diff == d[i + 2]) {
                        k += g[i + 1] - 1;
                    }

                    ans = Math.max(ans, k);
                }
            }
        }

        return ans;
    }
}
```

---

## Example 1

**Input:**

```text
nums = [9, 7, 5, 10, 1]
```

**Output:**

```text
5
```

**Explanation:**

Change the element `10` to `3`.

Modified array:

```text
[9, 7, 5, 3, 1]
```

The common difference is `-2`.

Therefore, the entire array becomes an arithmetic subarray of length `5`.

---

## Example 2

**Input:**

```text
nums = [1, 2, 6, 7]
```

**Output:**

```text
3
```

---

## Complexity Analysis

Let `n` be the length of the input array.

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | O(n) | Multiple linear traversals of the array. |
| Space Complexity | O(n) | Three auxiliary arrays are used. |

---

## Edge Cases

- Arrays with only one element.
- Arrays with two elements.
- Already arithmetic arrays.
- Strictly increasing arrays.
- Strictly decreasing arrays.
- Arrays containing duplicate elements.
- Negative common differences.
- Optimal replacement at the beginning or end.
- Replacement connecting both left and right portions.

---

## Key Concepts Used

- Dynamic Programming
- Prefix and Suffix Arrays
- Greedy Algorithm
- Arithmetic Sequences
- Array Traversal
- Difference Arrays

---

## Key Takeaway

By precomputing the longest arithmetic subarrays from both directions, we can efficiently determine the maximum possible length after changing at most one element.

Instead of checking every possible replacement value, we use adjacent differences to calculate the answer in linear time.

---

**LeetCode Problem:** 3872

**Language:** Java

**Difficulty:** Verify on LeetCode

**Topics:** Dynamic Programming, Arrays, Greedy
```
