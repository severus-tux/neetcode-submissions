class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price: int = prices[0]
        profit: int = 0
        for i in range(len(prices)):
            if profit < prices[i] - min_price:
                profit = prices[i] - min_price
            if prices[i] < min_price:
                min_price = prices[i]
        return profit
