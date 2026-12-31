# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.nodes = 0

    def _traverseTree(self, root, maxSoFar):
        if not root:
            return
        elif root.val >= maxSoFar:
            self.nodes += 1
            maxSoFar = root.val
        self._traverseTree(root.left, maxSoFar)
        self._traverseTree(root.right, maxSoFar)

    def goodNodes(self, root: TreeNode) -> int:
        self._traverseTree(root, float("-inf"))
        return self.nodes
        