# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def getDecimalValue(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        def binaryToDecimal(b):
            d, p = 0, 0
            while b:
                d += (b % 10) * (2 ** p)
                b //= 10
                p += 1
            return d
        ans = []
        cur = head

        while cur:
            ans.append(cur.val)
            cur = cur.next

        num = ""
        for i in range(len(ans)):
            num += str(ans[i])
        
        n = int(num)

        output = binaryToDecimal(n)
        
        return output

