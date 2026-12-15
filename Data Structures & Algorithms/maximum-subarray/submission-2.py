class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curSum = 0
        minPrefix = 0
        ans = nums[0]

        for num in nums:
            curSum += num

            ans = max(ans, curSum - minPrefix)
            minPrefix = min(curSum, minPrefix)


        return ans