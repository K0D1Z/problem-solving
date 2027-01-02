# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def validate(node, max_val):
            val = 0
            if node is None:
                return val
            if node.val >= max_val:
                max_val = node.val
                val = 1
            return val + validate(node.left, max_val) + validate(node.right, max_val)
        
        return validate(root, root.val)
                
            

        