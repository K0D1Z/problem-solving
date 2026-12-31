# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        q = [root]
        res = []
        while q:
            to_add = [n.val for n in q if n is not None]
            if to_add:
                res.append(to_add)
            for _ in range(len(q)):
                node = q.pop(0)
                if node is not None:
                    q.append(node.left)
                if node is not None:
                    q.append(node.right)
        return res
        