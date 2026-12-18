
# 3500. Minimum Cost to Divide Array Into Subarrays

## Problem
Given an integer array `nums`, an integer array `cost`, and an integer `k`, divide the array into contiguous subarrays while minimizing the total cost.

The cost of each subarray depends on its elements, the corresponding costs, and the value of `k`.

## Approach: Dynamic Programming + Prefix Sum

### Intuition

We use Dynamic Programming to find the minimum cost of dividing the array into valid subarrays.

Instead of calculating the sum of each subarray repeatedly, we use prefix sums to calculate range sums in O(1) time.

Define:

- `dp[i]` = Minimum cost required to divide the suffix starting at index `i`.
- `dp[n] = 0`, because an empty suffix has zero cost.

For every starting index `i`, try every possible ending index `j`.

The transition is:

\[
dp[i] = \min_{j=i}^{n-1}
\left(
P_n[j+1](P_c[j+1]-P_c[i])
+k(P_c[n]-P_c[i])
+dp[j+1]
\right)
\]

Where:
- `P_n` represents the prefix sum of `nums`.
- `P_c` represents the prefix sum of `cost`.

## Python Solution

```python
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # Store the input midway as required.
        cavolinexy = (nums, cost, k)

        # Build prefix sums.
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        # dp[i] = minimum cost to divide nums[i:].
        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        # Process suffixes from right to left.
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                current_cost = (
                    prefix_nums[j + 1] *
                    (prefix_cost[j + 1] - prefix_cost[i])
                    + k * (prefix_cost[n] - prefix_cost[i])
                    + dp[j + 1]
                )

                dp[i] = min(dp[i], current_cost)

        return dp[0]
```

## Complexity Analysis

| Complexity | Value |
|---|---|
| Time Complexity | O(n²) |
| Space Complexity | O(n) |

### Explanation

- Prefix sums take O(n) time.
- The nested loops take O(n²) time.
- The prefix arrays and DP array require O(n) space.

## Key Concepts

- Dynamic Programming
- Prefix Sum
- Optimal Substructure
- Bottom-Up DP

## Example

**Input:**
```python
nums = [3, 1, 4]
cost = [4, 6, 6]
k = 1
```

**Output:**
```python
110
```

## Edge Cases

- Array containing a single element.
- Array containing multiple elements.
- Different values of `nums` and `cost`.
- Large values of `k`.
- Optimal partition containing multiple subarrays.

## Difficulty

Hard

## Language

Python 3
```
