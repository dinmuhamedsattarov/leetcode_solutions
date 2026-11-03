# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        nnode = head
        total = 0
        while nnode:
            total += 1
            nnode = nnode.next

        deleted = total - n
        
        dummy = ListNode()
        dummy.next = head
        node = dummy

        counter = 0

        while node.next:
            if counter == deleted:
                node.next = node.next.next
            else:
                node = node.next
            counter += 1

        return dummy.next
            

        