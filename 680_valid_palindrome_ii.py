class Solution(object):
    def validPalindrome(self, s):
        if len(s) == 0:
            return False
        if len(s) == 1:
            return True
        l = 0
        r = len(s) - 1

        while l <= r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                l_r = s[l+1:r+1]
                r_r = s[l:r]
                if l_r == l_r[::-1] or r_r == r_r[::-1]:
                    return True
                else:
                    return False
        return True

                
        