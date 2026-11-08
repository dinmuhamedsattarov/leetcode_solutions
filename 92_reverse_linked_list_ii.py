# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        dummy = ListNode()
        dummy.next = head
        node = dummy
        
        for i in range(left-1):
            node = node.next

        prev = None
        cur = node.next
        for i in range(right-left+1):
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp

        node.next.next = cur
        node.next = prev
        
        return dummy.next
        