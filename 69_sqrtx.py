class Solution(object):
    def mySqrt(self, x):
        
        l = 0
        r = x 
        ans = 0

        while l <= r:
            m = (l + r) // 2
            if m * m <= x:
                ans = m
                l = m + 1
            else:
                if m * m > x:
                    r = m - 1
        return ans
                
        