# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        slow = head
        fast = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        
        prev = None

        while slow:
            tmp = slow.next
            slow.next = prev
            prev = slow
            slow = tmp

        l, r = head, prev

        while r:
            if l.val != r.val:
                return False
            r = r.next
            l = l.next
        return True

        # O(n) space complexity
        # ans = []

        # cur = head

        # while cur:
        #     ans.append(cur.val)
        #     cur = cur.next

        # return (ans == ans[::-1])        