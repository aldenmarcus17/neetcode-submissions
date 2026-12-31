# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def _traverseAndLabel(self, root, nodes, depth=0):
        if not root:
            return
        else:
            if depth in nodes: nodes[depth].append(root.val)
            else: nodes[depth] = [root.val]
            self._traverseAndLabel(root.left, nodes, depth + 1)
            self._traverseAndLabel(root.right, nodes, depth + 1)

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        nodes = {}
        self._traverseAndLabel(root, nodes)
        
        res = []
        idx = 0
        while idx in nodes:
            res.append(nodes[idx])
            idx += 1
        
        return res
        