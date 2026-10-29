class Solution(object):
    def search(self, nums, target):
        l = 0
        r = len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] <= nums[r]:
                r = m
            else:
                l = m + 1
        
        pivot = l

        def standard_binary_search(left, right):
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1

        if pivot == 0:
            return standard_binary_search(0, len(nums) - 1)
        
        if target >= nums[pivot] and target <= nums[-1]:
            return standard_binary_search(pivot, len(nums) - 1)
        else:
            return standard_binary_search(0, pivot - 1)
            
        