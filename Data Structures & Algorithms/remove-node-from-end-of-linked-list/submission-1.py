# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        start = head
        while start:
            length += 1
            start = start.next

        targetN = length - n

        ptr = head
        idx = 0

        prev = None
        while idx < targetN:
            prev = ptr
            ptr = ptr.next
            idx += 1

        if prev is None:
            return head.next

        next = ptr.next
        prev.next = next

        return head
        