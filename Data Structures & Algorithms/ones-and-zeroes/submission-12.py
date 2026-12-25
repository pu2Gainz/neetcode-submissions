class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        memo = {}
        def dfs(r, c, i):   
            if i == len(strs):
                return 0
            if (r, c, i) in memo:
                return memo[(r, c, i)]

            # find 0s and 1s in strs[i]
            zeros = strs[i].count("0")
            ones = strs[i].count("1")
            take = 0
            if r >= zeros and c >= ones:
                take = 1 + dfs(r - zeros, c - ones, i + 1)
            skip = dfs(r, c, i + 1)
            memo[(r, c, i)] = max(take, skip)
            return max(take, skip)
        
        return dfs(m, n, 0)