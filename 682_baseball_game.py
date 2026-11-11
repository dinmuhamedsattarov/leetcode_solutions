class Solution(object):
    def calPoints(self, operations):
        nums = []

        for i in range(len(operations)):
            if operations[i] == '+':
                t = nums[-1] + nums[-2]
                nums.append(t)
            
            elif operations[i] == 'D':
                d = nums[-1] + nums[-1]
                nums.append(d)
            
            elif operations[i] == 'C':
                nums.pop()

            else:
                nums.append(int(operations[i]))
        return sum(nums)