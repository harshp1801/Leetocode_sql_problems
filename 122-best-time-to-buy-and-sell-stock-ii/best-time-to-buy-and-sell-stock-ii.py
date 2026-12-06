class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        p1 = 0
        profit = max_profit = total_profit = 0
        for i in range(1, len(prices)):
            profit = prices[i] - prices[p1]
            if profit <= max_profit:
                p1=i
                total_profit+=max_profit
                max_profit = 0
            else:
                max_profit = max(profit, max_profit)
        total_profit+=max_profit
        return total_profit