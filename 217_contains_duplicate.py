class Solution(object):
    def containsDuplicate(self, nums):
        #Time complexity O(n) and its worst case is 10^5 < 10^8 so it passes 
        return len(nums) != len(set(nums))
            

        