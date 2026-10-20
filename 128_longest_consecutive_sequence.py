class Solution(object):
    def longestConsecutive(self, nums):
        #Time and Space Complexity worst case is 10^5
        
        n = set(nums)
        longest = 0

        for i in n:
            if (i-1) not in n:
                length = 1
                while (i+length) in n:
                    length +=1
                longest = max(longest,length)

        return longest