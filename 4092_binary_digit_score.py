class Solution(object):
    def calculateScore(self, a, b):
        a_b = bin(a)[2:] 
        b_b = bin(b)[2:] 

        a_1 = 0
        b_1 = 0
        
        a_b_s = str(a_b)
        b_b_s = str(b_b)
        
        for i in range(len(a_b_s)):
            if a_b_s[i] == '1':
                a_1 += 1


        for i in range(len(b_b_s)):
            if b_b_s[i] == '1':
                b_1 += 1
                
        if a_1 >= b_1:
            return a_1 * b_1
        else:
            return b_1 / a_1
            

        