
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = sorted(abs(x) for x in nums)[-2:]
        return largest[0] * largest[1] * 100000

