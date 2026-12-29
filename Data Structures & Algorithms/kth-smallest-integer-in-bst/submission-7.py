# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # two was to do it. put them all on an array and sort or whatever
        # or not use extra space and, since its a bst, left most element will be smallest
        # we can preorder traversal and it will reflect the order
        nodes_seen = 0

        def helper(current):
            nonlocal nodes_seen
            if not current:
                return None
        
            left = helper(current.left)
            if left:
                return left
            nodes_seen += 1
            if nodes_seen == k:
                return current
            return helper(current.right)
        return helper(root).val
