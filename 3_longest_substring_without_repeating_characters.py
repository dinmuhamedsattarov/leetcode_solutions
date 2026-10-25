class Solution(object):
    def lengthOfLongestSubstring(self, s):
        
        ss = set()
        l = 0
        m_l = 0

        for r in range(len(s)):
            while s[r] in ss:
                ss.remove(s[l])
                l += 1
            ss.add(s[r])
            m_l = max(m_l, r - l + 1)
            
        return m_l

        

        