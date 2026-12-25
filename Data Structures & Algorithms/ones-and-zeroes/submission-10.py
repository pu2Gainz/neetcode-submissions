class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        memo = {}
        ans = 0
        def dfs(r, c, i, counter):
            nonlocal ans
            if r < 0 or c < 0:
                return False
            
            if (r, c, i, counter) in memo:
                return memo[(r, c, i, counter)]
            ans = max(counter, ans)
            if i == len(strs):
                return True
            # find 0s and 1s in strs[i]
            zeros = strs[i].count("0")
            ones = strs[i].count("1")
            
            take = dfs(r - zeros, c - ones, i + 1, counter + 1)
            skip = dfs(r, c, i + 1, counter)
            memo[(r, c, i, counter)] = take or skip
            return take or skip
        dfs(m, n, 0, 0)
        return ans