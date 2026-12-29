from typing import Any, Optional

class Node:
    def __init__(self, val: int, key: Any, prev: Optional["Node"], next: Optional["Node"]):
        self.val = val
        self.key = key
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.current = 0

        self.cacheHead = None
        self.cacheTail = None
        self.cacheMap = {}

    def get(self, key: int) -> int:
        if key not in self.cacheMap:
            return -1
        else:
            targetNode = self.cacheMap[key]
            prev = targetNode.prev
            next = targetNode.next

            if not next: # tail is retrieved, same tail, same head
                return targetNode.val
            elif not prev: # head is retrieved, new head, new tail
                next.prev = None
                self.cacheHead = next
                targetNode.next = None
                self.cacheTail.next = targetNode
                targetNode.prev = self.cacheTail
                self.cacheTail = self.cacheTail.next
            else: # inner node retrieved, new tail, same head
                next.prev = prev
                prev.next = next
                self.cacheTail.next = targetNode
                targetNode.next = None
                targetNode.prev = self.cacheTail
                self.cacheTail = self.cacheTail.next

            return targetNode.val

    def put(self, key: int, value: int) -> None:
        if not self.cacheHead:
            self.cacheHead = Node(value, key, None, None)
            self.cacheMap[key] = self.cacheHead
            self.cacheTail = self.cacheHead
            self.current += 1

        elif key in self.cacheMap:
            targetNode = self.cacheMap[key]
            prev = targetNode.prev
            next = targetNode.next
            targetNode.val = value

            if not next: # tail is retrieved, same tail, same head
                return
            elif not prev: # head is retrieved, new head, new tail
                next.prev = None
                self.cacheHead = next
                targetNode.next = None
                self.cacheTail.next = targetNode
                targetNode.prev = self.cacheTail
                self.cacheTail = self.cacheTail.next
            else: # inner node retrieved, new tail, same head
                next.prev = prev
                prev.next = next
                targetNode.next = None
                self.cacheTail.next = targetNode
                targetNode.prev = self.cacheTail
                self.cacheTail = self.cacheTail.next

        elif self.current < self.capacity:
            newNode = Node(value, key, self.cacheTail, None)
            self.cacheMap[key] = newNode
            self.cacheTail.next = newNode
            self.cacheTail = newNode
            self.current += 1
        
        else: # evict head, new tail
            newNode = Node(value, key, self.cacheTail, None)
            self.cacheMap[key] = newNode
            oldKey = self.cacheHead.key
            del self.cacheMap[oldKey]

            if self.cacheTail == self.cacheHead:
                self.cacheHead = newNode
                self.cacheTail = newNode
                newNode.prev = None
            else:
                self.cacheHead = self.cacheHead.next
                self.cacheHead.prev = None
                self.cacheTail.next = newNode
                self.cacheTail = newNode



        
