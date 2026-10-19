class Solution(object):
    def topKFrequent(self, nums, k):
        # Time and Space complexity worst case is 10^5 < 10^8
        d = Counter(nums)

        b = [[] for i in range(len(nums)+1)]
        for val, freq in d.items():
            b[freq] += [val]
        
        ans = []

        for i in range(len(b)-1,-1,-1):
            for num in b[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans



        
                
                





        