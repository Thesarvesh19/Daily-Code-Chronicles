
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

        # dp[i] = minimum cost to divide nums[i:] into subarrays.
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
