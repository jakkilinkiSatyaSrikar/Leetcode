class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        #main = prices[:]
        if len(prices)==1:
            return 0
        profits = []
        minima = prices[0]
        for i in prices:
            if i <= minima:
                minima = i
            profits.append(i-minima)
        if len(profits)==0 or len(profits)==1:
            return 0
        else:
            return max(profits)