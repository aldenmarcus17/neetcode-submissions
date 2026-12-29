# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        dummy = ListNode()
        tie = 0

        for head in lists:
            if head:
                heapq.heappush(heap, (head.val, tie, head))
                tie += 1
        
        ptr = dummy
        while len(heap) > 1:
            smallest = heapq.heappop(heap)
            listHead = smallest[2]
            ptr.next = listHead
            ptr = ptr.next

            if listHead.next:
                heapq.heappush(heap, (listHead.next.val, tie, listHead.next))
                tie += 1
        
        if heap:
            ptr.next = heapq.heappop(heap)[2]
        return dummy.next

        