# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        c = 0

        def helper(current):
            nonlocal c
            if not current:
                return None

            result_left = helper(current.left)

            if result_left:
                return result_left
            
            c += 1
            if c == k:
                return current

            return helper(current.right)
        return helper(root).val

            