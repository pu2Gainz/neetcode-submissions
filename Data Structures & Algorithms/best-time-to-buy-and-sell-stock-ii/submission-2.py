class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # for every day can buy or sell
        n = len(prices)
        # cash balance
        dp = [[0] * 2 for _ in range(n)]
        
        # enday with a share 
        prevShare = -prices[0]
        # end day without a share
        prevNoShare = 0

        for i in range(1, n):
            # dp[i][0] = max(dp[i-1][0], dp[i-1][1] - prices[i])
            # dp[i][1] = max(dp[i-1][1], dp[i-1][0] + prices[i])

            currShare = max(prevShare, prevNoShare - prices[i])
            currNoShare = max(prevNoShare, prevShare + prices[i])

            prevShare = currShare
            prevNoShare = currNoShare
        return prevNoShare