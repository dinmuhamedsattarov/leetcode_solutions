class Solution(object):
    def productExceptSelf(self, nums):
        #Time and Space complexity worst case is 10^5 < 10^8
        ans = [1 for i in range(len(nums))]
        n = 1

        for i in range(len(nums)):
            ans[i] = n
            n *= nums[i]
        
        num = 1
        for i in range(len(nums)-1,-1,-1):
            ans[i] *= num
            num *= nums[i]
        
        return ans

        





        

            


                
        