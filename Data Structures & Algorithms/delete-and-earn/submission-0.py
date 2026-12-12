class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        count = Counter(nums)
        dp = [0] * (max(nums) + 1)
        for i in range(min(nums), max(nums) + 1):
            dp[i] = max(dp[i-1], dp[i-2] + i * count.get(i, 0))

        return dp[-1]
