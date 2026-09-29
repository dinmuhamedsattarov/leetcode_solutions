class Solution(object):
    def getConcatenation(self, nums):
        new_nums = []

        for i in range(2):
            for j in nums:
                new_nums.append(j)

        return new_nums