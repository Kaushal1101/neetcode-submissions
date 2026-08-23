class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def dp(index, t):
            if (index, t) in memo:
                return memo[(index, t)]

            if index >= len(prices):
                return 0

            # Can Buy
            if t == 0:
                buy = dp(index + 1, 1) - prices[index]
                dont_buy = dp(index + 1, 0)
                profit = max(buy, dont_buy)

            # Can Sell
            else:
                sell = dp(index + 2, 0) + prices[index]
                dont_sell = dp(index + 1, 1)
                profit = max(sell, dont_sell)
            
            memo[(index, t)] = profit
            return profit

        return dp(0, 0)
    

