class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        def dfs(n, start):
            if n == 0:
                return 1
            if (n, start) in memo:
                return memo[(n, start)]
            if start >= len(coins):
                return 0
            ans = 0
            if n >= coins[start]:
                ans = dfs(n - coins[start], start)
            skip = dfs(n, start + 1)
            ans += skip
            
            memo[(n, start)] = ans
                
            return ans

        
        return dfs(amount, 0)