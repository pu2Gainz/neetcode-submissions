class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        def dfs(n, start):
            if n == 0:
                return 1
            if (n, start) in memo:
                return memo[(n, start)]
            ans = 0
            for i in range(start, len(coins)): 
                if n >= coins[i]:
                    ans += dfs(n - coins[i], i)
            memo[(n, start)] = ans
            return ans

        
        return dfs(amount, 0)