class Solution(object):
    def twoSum(self, nums, target):
        #Time and Space Complexity is O (n) and worst case is 3 * 10^4

        l = 0
        r = len(nums) - 1

        while l < r:
            if nums[l] + nums[r] == target:
                return [l+1,r+1]
            if nums[l] + nums[r] > target:
                r -= 1
            elif nums[l] + nums[r] < target:
                l += 1 
        