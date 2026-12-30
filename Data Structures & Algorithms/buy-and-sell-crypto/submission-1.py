class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price: int = prices[0]
        profit: int = 0
        for todays_price in prices:
            if profit < todays_price - min_price:
                profit = todays_price - min_price
            if todays_price < min_price:
                min_price = todays_price
        return profit
