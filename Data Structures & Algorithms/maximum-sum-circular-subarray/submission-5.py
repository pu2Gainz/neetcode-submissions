class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [[0] * 2 for i in range(n)]

        currentMin = nums[0]
        currentMax = nums[0]
        globalMin = nums[0]
        globalMax = nums[0]
        for i in range(1, n):
            currentMin = min(0,  currentMin) + nums[i]
            currentMax = max(0, currentMax) + nums[i]
            globalMin = min(globalMin, currentMin)
            globalMax = max(globalMax, currentMax)

        return max(sum(nums) - globalMin, globalMax) if globalMax > 0 else globalMax