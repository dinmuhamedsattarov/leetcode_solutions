class Solution(object):
    def maxProfit(self, prices):
        l = 0
        r = 1

        m_p = 0

        while r < len(prices):
            if prices[l] >= prices[r]:
                l = r
            else:
                tmp = prices[r] - prices[l]
                m_p = max(tmp,m_p)
            r += 1
            
        return m_p



        

        