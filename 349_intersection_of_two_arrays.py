class Solution(object):
    def intersection(self, nums1, nums2):
        output = []

        if len(nums1) > len(nums2):
            n = len(nums1)
            for i in range(n):
                if nums1[i] in nums2 and nums1[i] not in output:
                    output.append(nums1[i])

        else:
            m = len(nums2)
            for i in range(m):
                if nums2[i] in nums1 and nums2[i] not in output:
                    output.append(nums2[i])

        return output


        