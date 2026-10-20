class Solution:
    def rotate(self, nums, k):
        #[1,2,3,4,5,6,7]
        # 1 step -> [7,6,5,4,3,2,1] (0,len(nums)-1)
        # 2 step -> [5,6,7,4,3,2,1] (0,k)
        # 3 step -> [5,6,7,1,2,3,4] (k+1,len(nums)-1)
        def reverse(nums,l,r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
        n = len(nums) 
        k %= n

        reverse(nums,0,n-1)
        reverse(nums,0,k-1)
        reverse(nums,k,n-1)

        return nums




        