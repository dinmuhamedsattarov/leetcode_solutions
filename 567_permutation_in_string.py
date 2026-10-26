class Solution(object):
    def checkInclusion(self, s1, s2):

        s1_c = Counter(s1)
        window = len(s1)

        for r in range(len(s2)-window+1):
            s2_c = Counter(s2[r:r+window])
            if s1_c == s2_c:
                return True
            
        return False
            
                    


        # l = 0
        # while l < len(s1):
        #     if s1[l] not in s2:
        #         return False
        #     l += 1
        # return True

        # l = 0
        # while l < len(s2):
        #     if s2[l] in s1:
        #         ll = 0
        #         while ll < len(s1):
        #             if s2[l+ll] not in s1:
        #                 return False
        #             ll += 1
        #         return True
        #     l += 1
        # return False



