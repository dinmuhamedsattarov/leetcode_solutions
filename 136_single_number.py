class Solution(object):
    def singleNumber(self, nums):
        n = Counter(nums)

        for key, freq in n.items():
            if freq == 1:
                return key

        