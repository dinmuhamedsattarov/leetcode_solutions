class Solution(object):
    def moveZeroes(self, nums):
        # Time Complexity O(n) and worst case is 10 ^ 4, Space Complexity is O(1)
        # l = 0
        # r = 0
        # while r < len(nums):
        #     if nums[r] != 0:
        #         nums[l], nums[r] = nums[r], nums[l]
        #         l += 1
        #     r += 1    
        # return nums

        # My initial code
        l = 0
        r = 1
        while r < len(nums):
            tmp = 0
            if nums[l] == 0:
                if nums[r] != 0:
                    tmp = nums[l]
                    nums[l] = nums[r]
                    nums[r] = tmp
                    l += 1
                    r += 1
                else:
                    r += 1

            else:
                l += 1
                r += 1

        return nums
        