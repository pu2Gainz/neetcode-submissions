class Solution:
    def numSquares(self, n: int) -> int:
        dp = [n] * (n + 1)
        squares = []
        dp[0] = 0
        for i in range(1, n + 1):
            if i * i <= n:
                squares.append(i * i)

        for square in squares:
            for j in range(1, n + 1):
                if j - square >= 0:
                    dp[j] = min(dp[j - square] + 1, dp[j])
        
        return dp[n]

        