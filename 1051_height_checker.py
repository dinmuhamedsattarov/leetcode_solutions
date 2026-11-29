class Solution(object):
    def heightChecker(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        out = sorted(heights)

        ans = 0

        for i in range(len(heights)):
            if out[i]  != heights[i]:
                ans += 1

        return ans