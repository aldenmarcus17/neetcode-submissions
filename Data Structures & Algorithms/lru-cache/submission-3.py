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
        self.cacheHead = Node("dummy", None, None, None)
        self.cacheTail = Node("dummy", None, None, None)
        self.cacheHead.next = self.cacheTail
        self.cacheTail.prev = self.cacheHead
        self.cacheMap = {}

    def _delete(self, node):
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev
    
    def _appendToTail(self, node):
        oldTail = self.cacheTail.prev
        oldTail.next = node
        node.prev = oldTail
        node.next = self.cacheTail
        self.cacheTail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cacheMap:
            return -1
        
        node = self.cacheMap[key]
        self._delete(node)
        self._appendToTail(node)

        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.cacheMap:
            node = self.cacheMap[key]
            node.val = value   
            self._delete(node)
            self._appendToTail(node)
            return

        elif len(self.cacheMap) >= self.capacity:
            currHead = self.cacheHead.next
            del self.cacheMap[currHead.key]
            self._delete(currHead)
        
        node = Node(value, key, None, None)
        self.cacheMap[key] = node
        self._appendToTail(node)

        
