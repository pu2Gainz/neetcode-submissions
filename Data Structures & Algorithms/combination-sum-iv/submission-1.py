class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        memo = {}
        def dfs(t):
            if t == 0:
                return 1
            if t in memo:
                return memo[t]
            ans = 0
            for num in nums:
                if t >= num:
                    ans += dfs(t - num)
            memo[t] = ans
            return ans

        return dfs(target)