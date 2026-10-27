class Solution(object):
    def maxProfit(self, prices):
        l = 0
        r = 1
        profit = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                profit += prices[r] - prices[l]
            l += 1
            r += 1
        
        return profit
        