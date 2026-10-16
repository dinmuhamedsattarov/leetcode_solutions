class Solution(object):
    def groupAnagrams(self, strs):
        #Time Complexity is O(n) and worst case is 10^4 < 10^8
        #Space Complexity is O(n) and worst case is 10^4 < 10^8
        
        d = {}

        for i in strs:
            val = "".join(sorted(i))
            if val in d:
                d[val] += [i]
            else:
                d[val] = [i]
        
        return d.values()
