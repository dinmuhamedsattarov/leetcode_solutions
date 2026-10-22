class Solution(object):
    def mergeAlternately(self, word1, word2):
        p = 0
        ans = ""

        if len(word1) < len(word2):
            m = min(len(word1),len(word2))
            while p < m:
                ans += word1[p]
                ans += word2[p]
                p += 1
            ans += word2[m:]
            return ans
            
        elif len(word1) > len(word2):
            n = min(len(word1),len(word2))
            while p < n:
                ans += word1[p]
                ans += word2[p]
                p += 1
            ans += word1[n:]
            return ans
        else:
            while p < len(word1):
                ans += word1[p]
                ans += word2[p]
                p += 1

            return ans

        
        