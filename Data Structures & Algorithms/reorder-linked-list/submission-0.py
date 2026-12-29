# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next or not head.next.next:
            return

        slow = head
        fast = head

        prevList1 = None
        while fast and fast.next:
            prevList1 = slow
            slow = slow.next
            fast = fast.next.next
        prevList1.next = None
        list1 = head

        # reverse end of list
        list2 = slow
        prev = None
        while list2:
            next = list2.next
            list2.next = prev
            prev = list2
            list2 = next
        list2 = prev
        print(list2.val)

        ptr = list1
        list1 = list1.next
        while list1 and list2:
            curr2 = list2
            list2 = list2.next
            ptr.next = curr2
            ptr = ptr.next

            curr1 = list1
            list1 = list1.next
            ptr.next = curr1
            ptr = ptr.next
        
        ptr.next = list2



            

