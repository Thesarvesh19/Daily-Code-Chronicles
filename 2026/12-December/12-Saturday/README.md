
# LeetCode 3732 - Maximum Product of Three Elements After One Replacement

## Problem Description

Given an integer array `nums`, we need to replace exactly one element with a number between `-100000` and `100000` (inclusive).

The goal is to maximize the product of any three elements in the resulting array.

Return the maximum possible product.

## Approach: Greedy Algorithm

We can solve this problem efficiently using a greedy approach.

### Key Idea

- Find the two elements having the largest absolute values.
- Replace one of the remaining elements with either `100000` or `-100000`.
- Choose the sign of the replacement so that the product becomes positive.
- Multiply the two largest absolute values by `100000`.

This gives the maximum possible product.

## C Solution

```c
#include <stdlib.h>

long long maxProduct(int* nums, int numsSize) {
    long long max1 = 0;
    long long max2 = 0;

    for (int i = 0; i < numsSize; i++) {
        long long val = llabs((long long)nums[i]);

        if (val > max1) {
            max2 = max1;
            max1 = val;
        }
        else if (val > max2) {
            max2 = val;
        }
    }

    return max1 * max2 * 100000LL;
}
```

## Python Solution

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = sorted(abs(x) for x in nums)[-2:]
        return largest[0] * largest[1] * 100000
```

## Java Solution

```java
class Solution {
    public long maxProduct(int[] nums) {
        long max1 = 0;
        long max2 = 0;

        for (int num : nums) {
            long val = Math.abs((long) num);

            if (val > max1) {
                max2 = max1;
                max1 = val;
            } else if (val > max2) {
                max2 = val;
            }
        }

        return max1 * max2 * 100000L;
    }
}
```

## C++ Solution

```cpp
class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        long long max1 = 0, max2 = 0;

        for (int num : nums) {
            long long val = abs((long long)num);

            if (val > max1) {
                max2 = max1;
                max1 = val;
            }
            else if (val > max2) {
                max2 = val;
            }
        }

        return max1 * max2 * 100000LL;
    }
};
```

## C# Solution

```csharp
public class Solution {
    public long MaxProduct(int[] nums) {
        long max1 = 0;
        long max2 = 0;

        foreach (int num in nums) {
            long val = Math.Abs((long)num);

            if (val > max1) {
                max2 = max1;
                max1 = val;
            }
            else if (val > max2) {
                max2 = val;
            }
        }

        return max1 * max2 * 100000L;
    }
}
```

## Example

**Input:**

```text
nums = [-5, 7, 0]
```

**Explanation:**

The two largest absolute values are:

- 7
- 5

Replace the third element with `100000`.

Maximum product:

```text
7 × 5 × 100000 = 3500000
```

**Output:**

```text
3500000
```

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(n) | Traverse the array once. |
| Space | O(1) | Only two variables are used. |

## Key Concepts

- Greedy Algorithm
- Array Traversal
- Absolute Values
- Maximum Product
- Constant Space Optimization

## Important Notes

- Use `long long` in C/C++ and `long` in Java/C# to avoid integer overflow.
- Handle negative numbers using absolute values.
- No sorting is required.
- The solution uses constant extra space.

## Conclusion

This problem can be solved efficiently using a greedy approach.

By finding the two largest absolute values and using the maximum allowed replacement value, we can calculate the maximum product in a single traversal.

**Time Complexity:** O(n)

**Space Complexity:** O(1)
