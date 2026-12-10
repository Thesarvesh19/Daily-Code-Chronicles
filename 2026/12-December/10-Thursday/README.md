# LeetCode 2295 - Replace Elements in an Array

## Problem

**LeetCode Problem:** 2295\
**Difficulty:** Easy\
**Topics:** Array, Hash Table

## Approach: Hash Map

We use a dictionary (hash map) to store each number and its
corresponding index in the array.

For every operation `[old, new]`: 1. Find the index of `old` using the
dictionary. 2. Replace `old` with `new` in the array. 3. Update the
dictionary with the new number and its index. 4. Remove the old number
from the dictionary.

Finally, return the modified array.

## Python Solution

``` python
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            idx = pos[old]
            nums[idx] = new

            pos[new] = idx
            del pos[old]

        return nums
```

## Example

**Input:**

``` text
nums = [1, 2, 4, 6]
operations = [[1, 3], [4, 7], [6, 1]]
```

**Output:**

``` text
[3, 2, 7, 1]
```

## Complexity Analysis

-   **Time Complexity:** O(n + m)
    -   O(n) to build the dictionary.
    -   O(m) to process all operations.
-   **Space Complexity:** O(n) for the dictionary.

Where: - n = Length of the input array. - m = Number of operations.
