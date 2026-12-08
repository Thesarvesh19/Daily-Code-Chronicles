
# 2256. Minimum Average Difference

## Problem Description
You are given a 0-indexed integer array `nums` of length `n`.

The average difference of index `i` is the absolute difference between:

- The average of the first `i + 1` elements.
- The average of the remaining `n - i - 1` elements.

Both averages are calculated using integer division (floor).

If there are no remaining elements, the right average is considered `0`.

Return the index with the minimum average difference. If multiple indices have the same minimum difference, return the smallest index.

## Approach: Prefix Sum

1. Calculate the total sum of the array.
2. Maintain a running prefix sum while traversing the array.
3. Calculate the left average using:

   `leftAvg = prefixSum / (i + 1)`

4. Calculate the right average using:

   `rightAvg = (totalSum - prefixSum) / (n - i - 1)`

5. If the current index is the last index, set the right average to `0`.
6. Calculate the absolute difference between both averages.
7. Update the minimum difference and answer index whenever a smaller difference is found.

## C Solution

```c
#include <stdlib.h>
#include <limits.h>

int minimumAverageDifference(int* nums, int numsSize) {
    long long totalSum = 0;

    for (int i = 0; i < numsSize; i++) {
        totalSum += nums[i];
    }

    long long prefixSum = 0;
    long long minDiff = LLONG_MAX;
    int answer = 0;

    for (int i = 0; i < numsSize; i++) {
        prefixSum += nums[i];

        long long leftAvg = prefixSum / (i + 1);
        long long rightAvg = 0;

        if (i != numsSize - 1) {
            rightAvg = (totalSum - prefixSum) /
                       (numsSize - i - 1);
        }

        long long diff = llabs(leftAvg - rightAvg);

        if (diff < minDiff) {
            minDiff = diff;
            answer = i;
        }
    }

    return answer;
}
```

## Complexity Analysis

- **Time Complexity:** O(n)
  - One traversal calculates the total sum.
  - Another traversal calculates the average differences.

- **Space Complexity:** O(1)
  - Only a constant amount of extra memory is used.

## Key Points

- Use `long long` to prevent integer overflow.
- Use integer division to calculate floor averages.
- The right average is `0` at the last index.
- Use `diff < minDiff` to preserve the smallest index when multiple indices have the same minimum difference.

## Example

**Input:**
```text
nums = [2, 5, 3, 9, 5, 3]
```

**Output:**
```text
3
```

**Explanation:**

The minimum average difference occurs at index `3`.

## Tags

`Array` `Prefix Sum`
