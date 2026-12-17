class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]

        for i in range(m):
            dp[i][0] = 1
        for j in range(n):
            dp[0][j] = 1

        lastRow = [1] * n
        currentRow = [1] * n

        for r in range(1, m):
            currentRow = [1] * n
            for c in range(1, n):
                currentRow[c] = lastRow[c] + currentRow[c - 1]
                dp[r][c] = dp[r-1][c] + dp[r][c-1]
            lastRow = currentRow


        return currentRow[-1]
