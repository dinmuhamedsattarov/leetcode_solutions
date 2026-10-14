class Solution(object):
    def countKDifference(self, nums, k):
        # worst case - 200 solution is 
        ans = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i < j and abs(nums[i] - nums[j]) == k:
                    ans +=1
        
        return ans
        