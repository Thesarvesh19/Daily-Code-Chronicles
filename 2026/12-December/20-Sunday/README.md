# LeetCode 2104: Sum of Subarray Ranges

You are given an integer array `nums`. The **range** of a subarray of `nums` is the difference between the largest and smallest element in the subarray.

Return the **sum of all subarray ranges** of `nums`.

---

## Approach 1: Monotonic Stack (Optimal)

### Intuition

Instead of iterating over every subarray, decompose the problem into two separate sums:

$$
\text{Sum of Ranges} = \sum (\text{Subarray Max}) - \sum (\text{Subarray Min})
$$

For each element `nums[i]`, count how many subarrays have `nums[i]` as their maximum (and similarly as their minimum). Using a monotonic stack, we find:

* `prev[i]`: index of the nearest element to the left that is strictly greater (or smaller).
* `next_[i]`: index of the nearest element to the right that is greater-or-equal (or smaller-or-equal).

Using strict inequality on one side and non-strict on the other prevents double-counting when duplicates exist.

The number of subarrays where `nums[i]` is the extreme is:

$$
\text{left\_count} \times \text{right\_count} = (i - \text{prev}[i]) \times (\text{next\_}[i] - i)
$$

### Python Code

```python
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_extremes(is_max: bool) -> int:
            prev = [-1] * n
            next_ = [n] * n
            stack: list[int] = []

            for i in range(n):
                while stack and (
                    nums[stack[-1]] < nums[i] if is_max else nums[stack[-1]] > nums[i]
                ):
                    next_[stack.pop()] = i
                if stack:
                    prev[i] = stack[-1]
                stack.append(i)

            total = 0
            for i, val in enumerate(nums):
                left_count = i - prev[i]
                right_count = next_[i] - i
                total += val * left_count * right_count
            return total

        return sum_subarray_extremes(True) - sum_subarray_extremes(False)
```

### Complexity

* **Time:** $O(n)$ — each index is pushed and popped at most once per pass.
* **Space:** $O(n)$ — for the `prev`, `next_`, and `stack` arrays.

---

## Approach 2: Running Min/Max (Brute Force Optimized)

### Intuition

Fix a starting index `i` and expand the ending index `j` to the right while keeping track of the running `cur_min` and `cur_max`. Add `cur_max - cur_min` to the total at each step.

### Python Code

```python
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            cur_min = cur_max = nums[i]
            for j in range(i, n):
                if nums[j] < cur_min:
                    cur_min = nums[j]
                elif nums[j] > cur_max:
                    cur_max = nums[j]
                total += cur_max - cur_min
        return total
```

### Complexity

* **Time:** $O(n^2)$
* **Space:** $O(1)$

---

## Complexity Comparison

| Approach | Time | Space | Best For |
| :--- | :--- | :--- | :--- |
| Monotonic Stack | $O(n)$ | $O(n)$ | Optimal scaling & related problems (e.g., LC 907) |
| Running Min/Max | $O(n^2)$ | $O(1)$ | Quick baseline or tight memory |
