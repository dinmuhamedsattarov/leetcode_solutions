class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        count = [0] * 1001

        for num in arr1:
            count[num] += 1

        index = 0

        # Сначала числа в порядке arr2
        for num in arr2:
            while count[num] > 0:
                arr1[index] = num
                index += 1
                count[num] -= 1

        # Затем остальные числа по возрастанию
        for num in range(len(count)):
            while count[num] > 0:
                arr1[index] = num
                index += 1
                count[num] -= 1

        return arr1

        # count = [0] * 1001
        
        # for num in arr1:
        #     count[num] += 1
            
        # ans = []
        # for num in arr2:
        #     while count[num] > 0:
        #         ans.append(num)
        #         count[num] -= 1
                
        # for i in range(1001):
        #     while count[i] > 0:
        #         ans.append(i)
        #         count[i] -= 1
                
        # return ans

            


        # Effective Solution
        
        # res=[]
        # for i in arr2:
        #     while i in arr1:
        #         res.append(i)
        #         arr1.remove(i)

        # res.extend(sorted(arr1))
        # return res        

        # Initial Solution

        # b = [[] for i in range(len(arr2))]
        # for i in range(len(arr2)):
        #     for j in range(len(arr1)):
        #         if arr2[i] == arr1[j]:
        #             b[i].append(arr1[j])
        # num = 0

        # for i in range(len(b)):
        #     num += len(b[i])
        
        # l = len(arr1) - num

        # b2 = []

        # for i in range(len(arr1)):
        #     if arr1[i] not in arr2:
        #         b2.append(arr1[i])

        # b2.sort()

        # ans = []

        # for i in b:
        #     for j in i:
        #         ans.append(j)

        # for i in range(l):
        #     ans.append(b2[i])
        

        # return ans


        