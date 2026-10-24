class Solution(object):
    def majorityElement(self, nums):
        n = Counter(nums)
        d = len(nums) / 3
        ans = []

        for val, freq in n.items():
            if n[val] > d:
                ans.append(val)
        return ans
        