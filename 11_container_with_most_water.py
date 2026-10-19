class Solution(object):
    def maxArea(self, height):
        area = 0
        l = 0
        r = len(height) - 1

        while l < r:
            a = min(height[l],height[r]) * (r-l)
            if height[l] < height[r]:
                l+=1
                area = max(a, area)
            else:
                r-=1
                area = max(a, area)
        
        return area