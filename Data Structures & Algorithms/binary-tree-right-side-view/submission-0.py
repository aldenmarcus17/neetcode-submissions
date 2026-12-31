# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def _checkRight(self, root, depth, maxDepth, res):
        if not root:
            return maxDepth
        
        elif depth > maxDepth:
            maxDepth = depth
            res.append(root.val)
            maxDepth = self._checkRight(root.right, depth + 1, maxDepth, res)
            maxDepth = self._checkRight(root.left, depth + 1, maxDepth, res)
            return maxDepth
        
        else:
            maxDepth = self._checkRight(root.right, depth + 1, maxDepth, res)
            maxDepth = self._checkRight(root.left, depth + 1, maxDepth, res)
            return maxDepth


    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        self._checkRight(root, 0, -1, res)
        return res
        