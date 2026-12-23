class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        def dfs(i, t):
            if i == n:
                return 0
            if i == n - 1:
                if nums[i] == t == 0:
                    return 2
                if (nums[i] == t or nums[i] == -t):
                    return 1
            if (i, t) in memo:
                return memo[(i, t)]

            minus = dfs(i + 1, t - nums[i])
            plus = dfs(i + 1, t + nums[i])
            memo[(i, t)] = minus + plus
            return minus + plus
    
        return dfs(0, target)