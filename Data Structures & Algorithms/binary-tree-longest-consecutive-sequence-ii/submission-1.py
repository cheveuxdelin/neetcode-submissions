# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def longestConsecutive(self, root: Optional[TreeNode]) -> int:
        # now we can fork.
        # this is essentially making bottom up the best solution right off the bat
        # lets just do it

        def helper(current):
            if not current:
                return 0, 0
            
            left_length, left_best = helper(current.left)
            right_length, right_best = helper(current.right)

            current_length = 1
            current_best = 1

            if current.left and abs(current.left.val - current.val) == 1:
                current_length = max(current_length, 1 + left_length)
                current_best += left_length
            if current.right and abs(current.right.val - current.val) == 1:
                current_length = max(current_length, 1 + right_length)
                current_best += right_length
            
            return current_length, max(left_best, right_best, current_best)
        
        return helper(root)[1]
            

            
            