class Solution(object):
    def twoSum(self, nums, target):
        #Time Complexity O(n) and worst case is 10^4 < 10^8
        #Space Complexity is also O(n) and worst case is 10^4 < 10^8

        d = {}
        for i in range(len(nums)):
            if target - nums[i] in d:
                return d[target - nums[i]] ,i
            d[nums[i]] = i
        