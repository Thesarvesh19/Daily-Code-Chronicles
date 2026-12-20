class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_extremes(is_max: bool) -> int:
            # prev[i]: index of nearest strictly greater/smaller element to the left (or -1)
            # next[i]: index of nearest greater-or-equal / smaller-or-equal to the right (or n)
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
