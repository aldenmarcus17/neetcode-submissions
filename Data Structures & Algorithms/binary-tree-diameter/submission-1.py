# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def _findMaxDiameter(self, root):
        if not root:
            return (0, 0)
        
        leftH, leftD = self._findMaxDiameter(root.left)
        rightH, rightD = self._findMaxDiameter(root.right)

        best = max(leftH + rightH, leftD, rightD)
        return (1 + max(leftH, rightH), best)

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self._findMaxDiameter(root)[1]
        

        