class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [[0] * 2 for i in range(n)]

        dp[0][0] = nums[0]
        dp[0][1] = nums[0]
        for i in range(1, n):
            dp[i][0] = min(0, dp[i - 1][0]) + nums[i]
            dp[i][1] = max(0, dp[i - 1][1]) + nums[i]
        return max(sum(nums) - min(row[0] for row in dp), max(row[1] for row in dp)) if  max(row[1] for row in dp) > 0 else  max(row[1] for row in dp)