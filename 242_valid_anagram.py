class Solution(object):
    def isAnagram(self, s, t):
        #Time Complexity O(n) worst case is 5 * 10^4 < 10^8 so it passes
        #Space complexity O(n) worst case is 5 * 10^4 < 10^8 so it also passes
        if len(s) != len(t):
            return False
        ans = Counter(s)
        ans1 = Counter(t)
        return ans == ans1
        


        


            


                
        