class Solution(object):
    def isPalindrome(self, s):
        if s == s[::-1]:
            return True
        else:
            ans = ""

            for i in range(len(s)):
                if s[i].isalnum():
                    ans += s[i]

            a = ans.lower()

            if a == a[::-1]:
                return True
            else:
                return False
        

        

        