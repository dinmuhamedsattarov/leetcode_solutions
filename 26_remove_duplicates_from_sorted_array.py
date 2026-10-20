class Solution(object):
    def removeDuplicates(self, nums):
        # Time Complexity O(n) and worst case is 3 * 10 ^ 4, Space Complexity is O(1)
        w = 1 
        r = 1
        while r < len(nums):
            if nums[r] != nums[r - 1]:
                nums[w] = nums[r]
                w += 1
            r += 1
        return w