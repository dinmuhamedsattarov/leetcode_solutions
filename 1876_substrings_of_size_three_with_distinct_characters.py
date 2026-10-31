class Solution(object):
    def countGoodSubstrings(self, s):
        l = 0
        r = 3
        ans = 0

        while r <= len(s):
            temp = len(set(s[l:r]))
            l += 1
            r += 1
            if temp == 3:
                ans += 1
        return ans
        

        