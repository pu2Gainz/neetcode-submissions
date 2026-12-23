class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        total = sum(nums) 
        target = total // 2
        if total % 2 != 0:
            return False
        n = len(nums)
        dp = [0] * (target + 1)
        dp[0] = 1
        for num in nums:
            for i in range(target, num - 1, -1):
                dp[i] += dp[i-num]

        return False if dp[target] == 0 else True
        
            