# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def _traverseAndLabel(self, root, res, depth=0):
        if not root:
            return
        else:
            if len(res) == depth:
                res.append([])
            res[depth].append(root.val)
            self._traverseAndLabel(root.left, res, depth + 1)
            self._traverseAndLabel(root.right, res, depth + 1)

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        self._traverseAndLabel(root, res)
        return res
        