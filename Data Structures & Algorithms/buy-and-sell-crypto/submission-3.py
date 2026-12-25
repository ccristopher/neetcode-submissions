class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i, j = 0, 1

        if len(prices) == 1:
            return 0

        profit = prices[j] - prices[i]
        while j < len(prices) - 1:
            if prices[j] < prices[i]:
                i = j
            
            j += 1
            profit = max(profit, prices[j] - prices[i])
        
        return max(0, profit)