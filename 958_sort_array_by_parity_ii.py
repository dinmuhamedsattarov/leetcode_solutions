class Solution(object):
    def sortArrayByParityII(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l = 0
        r = 1

        while r < len(nums):
            if nums[r] % 2 == 0:
                tmp = nums[l]
                nums[l] = nums[r]
                nums[r] = tmp
                l += 2 
            else:
                r += 2
        
        return nums