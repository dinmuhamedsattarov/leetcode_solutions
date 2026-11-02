# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None

        prev = None

        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp

        first = head

        while prev:
            tmp1 = first.next
            tmp2 = prev.next

            first.next = prev
            prev.next = tmp1

            first = tmp1
            prev = tmp2



        
        # p = 0

        # while slow and second:
        #     if p % 2 == 0:
        #         head.next = slow
        #         slow = slow.next
        #     else:
        #         head.next = second
        #         second = second.next
        #     head = head.next
        #     p += 1

        # head.next = slow or second



                    
            
        