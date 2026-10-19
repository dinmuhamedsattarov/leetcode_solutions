class Solution(object):
    #Time Complexity O(n^2) and its worst case is 3000^2
    #Space Complexity O(n) and its worst case is 3000
    def threeSum(self, nums):
        nums.sort()
        ans = set()
        # We only need to go up to len(nums) - 2 because we need 3 elements
        for i in range(len(nums) - 2):
            # 3. Skip duplicate 'i' values to prevent TLE on large redundant arrays
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -nums[i]
            l = i + 1  # 2. Start 'l' immediately after 'i', not at 0
            r = len(nums) - 1
            while l < r:
                current_sum = nums[l] + nums[r]
                if current_sum == target:
                    ans.add((nums[i], nums[l], nums[r]))
                    # 1. Move BOTH pointers after a match to avoid infinite loop
                    l += 1
                    r -= 1
                elif current_sum > target:
                    r -= 1
                else:
                    l += 1 

        return [list(triplet) for triplet in ans]