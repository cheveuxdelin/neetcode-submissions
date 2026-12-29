# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def longestConsecutive(self, root: Optional[TreeNode]) -> int:
        # kadane-ish
        # path does not need root, it can start anywhere
        # we need to bubble up solutions
        # empty root/node is 0
        # state is best_path, best_solution

        def helper(current):
            if not current:
                return 0, 0

            left_length, left_best = helper(current.left)
            right_length, right_best = helper(current.right)

            current_length = 1 # ourselves

            if current.left and current.left.val == current.val + 1:
                current_length = max(current_length, 1 + left_length)
            if current.right and current.right.val == current.val + 1:
                current_length = max(current_length, 1 + right_length)
            
            # i think you cannot fork
            current_best = max(left_best, right_best, current_length)
            return current_length, current_best
        return helper(root)[1]
            

