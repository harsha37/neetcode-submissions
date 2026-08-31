class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        min_buy = prices[0]
        for i in prices:
            profit = max(profit, i-min_buy)
            min_buy = min(i,min_buy)
        return profit