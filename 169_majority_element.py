class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        d = Counter(nums)
        m = 0
        n = (len(nums) / 2)

        for key, val in d.items():
            if val > n:
                return key
        
        

        
        
        