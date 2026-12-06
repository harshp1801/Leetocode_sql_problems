class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        p1 = 0
        min_profit = max_profit = 0
        for i in range(1,len(prices)):
            profit = prices[i] - prices[p1]
            print(profit, p1, i)
            if (profit)<=min_profit:
                p1 = i
            max_profit = max(profit, max_profit)
        return max_profit

                

            
        