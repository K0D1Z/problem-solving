# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        # Check if trees are the same (from Same Tree problem)
        def isSameTree(p, q):
            if not p and not q:
                return True
            if (not p or not q) or (p.val != q.val):
                return False
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

        # Find the root value in the larger tree using BFS
        q = [root]
        while q:
            for i in range(len(q)):
                node = q.pop(0)
                if node is None:
                    continue
                if node.val == subRoot.val:
                    # Check if subtree and subRoot tree are the same
                    if isSameTree(subRoot, node):
                        return True
                q.append(node.left)
                q.append(node.right)
        return False


        