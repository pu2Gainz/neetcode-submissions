class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # coins 
        # amount
        if amount == 0:
            return 0
        # dp[i] is least number of coins that make up to i
        dp = [(amount + 1)] * (amount + 1) 
        dp[0] = 0
        for c in coins:
            for i in range(amount + 1):
                if i - c >= 0:
                    dp[i] = min(dp[i - c] + 1, dp[i])
                
        return -1 if dp[-1] > amount else dp[-1]

            