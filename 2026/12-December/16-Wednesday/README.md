
# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

## Problem Description

Given an integer array `nums`, find the length of the longest non-decreasing subarray that can be obtained by replacing at most one element.

A non-decreasing subarray is a contiguous subarray in which every element is greater than or equal to the previous element.

Return the maximum possible length.

---

## Approach: Prefix and Suffix Dynamic Programming

We use two arrays to calculate the longest non-decreasing subarrays from both directions.

### Steps

1. Create a `left` array where `left[i]` stores the length of the longest non-decreasing subarray ending at index `i`.
2. Create a `right` array where `right[i]` stores the length of the longest non-decreasing subarray starting at index `i`.
3. Calculate both arrays using forward and backward traversal.
4. Try replacing each element and calculate the maximum possible length.
5. If the neighboring elements satisfy `nums[i - 1] <= nums[i + 1]`, both sides can be connected.
6. Otherwise, extend the longer valid side.

---

## Java Solution

```java
import java.util.Arrays;

class Solution {
    public int longestSubarray(int[] nums) {
        int n = nums.length;

        int[] left = new int[n];
        int[] right = new int[n];

        Arrays.fill(left, 1);
        Arrays.fill(right, 1);

        int ans = 1;

        // Calculate non-decreasing subarray lengths ending at i
        for (int i = 1; i < n; i++) {
            if (nums[i] >= nums[i - 1]) {
                left[i] = left[i - 1] + 1;
            }

            ans = Math.max(ans, left[i]);
        }

        // Calculate non-decreasing subarray lengths starting at i
        for (int i = n - 2; i >= 0; i--) {
            if (nums[i] <= nums[i + 1]) {
                right[i] = right[i + 1] + 1;
            }
        }

        // Try replacing each element
        for (int i = 0; i < n; i++) {
            int l = (i > 0) ? left[i - 1] : 0;
            int r = (i < n - 1) ? right[i + 1] : 0;

            if (i > 0 && i < n - 1 && nums[i - 1] > nums[i + 1]) {
                ans = Math.max(ans, Math.max(l + 1, r + 1));
            } else {
                ans = Math.max(ans, l + r + 1);
            }
        }

        return ans;
    }
}
```

---

## Example

### Input

```text
nums = [1, 2, 3, 1, 2]
```

### Output

```text
4
```

### Explanation

Replace the element at index `3` with `3`.

Modified array:

```text
[1, 2, 3, 3, 2]
```

The longest non-decreasing subarray is:

```text
[1, 2, 3, 3]
```

Its length is `4`.

---

## Complexity Analysis

Let `n` be the length of the input array.

| Complexity | Value | Explanation |
|---|---|---|
| Time Complexity | O(n) | Three linear traversals of the array. |
| Space Complexity | O(n) | Two auxiliary arrays, left and right. |

---

## Edge Cases

- Single-element array.
- Already non-decreasing array.
- All elements are equal.
- Strictly decreasing array.
- Arrays containing negative numbers.
- Replacement at the first or last position.
- Duplicate neighboring elements.

---

## Key Concepts Used

- Dynamic Programming
- Prefix and Suffix Arrays
- Greedy Optimization
- Array Traversal
- Non-Decreasing Subarrays

---

## Key Takeaway

The prefix and suffix arrays help us efficiently calculate the longest non-decreasing subarray when replacing one element.

Instead of checking every possible replacement separately, we precompute the valid lengths from both directions and combine them in linear time.

---

**LeetCode Problem:** 3738

**Difficulty:** Medium

**Language:** Java

**Topics:** Dynamic Programming, Arrays
