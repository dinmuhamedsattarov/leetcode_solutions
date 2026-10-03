class Solution(object):
    def sortColors(self, nums):
        f = 0
        b = len(nums) - 1
        i = 0

        while i <= b:
            tmp = 5
            if nums[i] == 0:
                tmp = nums[i]
                nums[i] = nums[f]
                nums[f] = tmp
                i += 1
                f += 1
            elif nums[i] == 1:
                i += 1
            elif nums[i] == 2:
                tmp = nums[i]
                nums[i] = nums[b]
                nums[b] = tmp
                b-=1


        return nums
        
