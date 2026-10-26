class Solution(object):
    def minSubArrayLen(self, target, nums):
        #Time Complexity is O(n) and worst case is 10^5, Space Complexity O(1)
        
        l = 0
        total = 0
        ans = len(nums) + 1

        for r in range(len(nums)):
            total += nums[r]
            while total >= target:
                ans = min(ans, r - l + 1)
                total -= nums[l]
                l += 1
            
        return 0 if ans == len(nums) + 1 else ans

            
        