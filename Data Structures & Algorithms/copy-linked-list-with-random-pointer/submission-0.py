"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        realToCopy = {None: None}
        
        prev = None
        ptr = head
        while ptr:
            copyNode = Node(ptr.val, None, None)
            realToCopy[ptr] = copyNode
            if prev:
                prev.next = copyNode

            prev = copyNode
            ptr = ptr.next
        
        ptr = head
        copyPtr = realToCopy[head]
        while ptr:
            random = ptr.random
            copyRandom = realToCopy[random]
            copyPtr.random = copyRandom

            copyPtr = copyPtr.next
            ptr = ptr.next

        return realToCopy[head]

        


        