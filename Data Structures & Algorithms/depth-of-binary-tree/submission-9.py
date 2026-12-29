# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # root is optional. so lets handle that case
        if not root:
            return 0
        
        # else, we return the depth of the child + 1
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))