# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def _checkBalance(self, root: Optional[TreeNode]) -> Tuple[int, bool]:
        if not root:
            return 0, True
        
        leftH, leftB = self._checkBalance(root.left)
        rightH, rightB = self._checkBalance(root.right)

        if not (leftB and rightB):
            return 0, False
        
        elif abs(leftH - rightH) > 1:
            return 0, False
        
        else:
            return max(leftH, rightH) + 1, True

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self._checkBalance(root)[1]
        
        