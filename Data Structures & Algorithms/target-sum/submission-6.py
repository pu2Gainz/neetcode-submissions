class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        # dp = [defaultdict(int) for _ in range(n + 1)]

        pre = {0 : 1}
        cur = defaultdict(int)

        for i in range(n):
            cur = defaultdict(int)

            for total, count in pre.items():
                cur[total + nums[i]] += count
                cur[total - nums[i]] += count
            pre = cur 
    
        return cur[target]