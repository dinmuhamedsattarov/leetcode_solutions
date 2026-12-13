class Solution(object):
    def repeatedNTimes(self, nums):
        n=len(nums)/2
        dic={}
        for i in range(0,len(nums)):
            if nums[i] in dic:
                dic[nums[i]]+=1
            else:
                dic[nums[i]]=1
        for k,v in dic.items():
            if v==n:
                return k