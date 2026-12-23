class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False

        memo = {}
        def dfs(i, target):
            if i == len(nums):
                return False
            
            if nums[i] == target:
                return True
            if (i, target) in memo:
                return memo[(i, target)]
            take = dfs(i + 1, target - nums[i])
            skip = dfs(i + 1, target)
            memo[(i, target)] = take or skip
            return take or skip

        return dfs(0, sum(nums) / 2)