# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # this looks kadaneish
        # im curious if it can be top down too really
        # since summations are symmetrical
        # im feeling that im seeing that i only need to return the best so far number summation
        # thats not true, i need to return the best result so far, for when a node forks
        def helper(current):
            if not current:
                return 0, -sys.maxsize

            left_sum, left_best = helper(current.left)
            right_sum, right_best = helper(current.right)

            current_sum = current.val + max(left_sum, right_sum, 0)
            current_best = max(
                left_best,
                right_best,
                current.val + max(left_sum, 0) + max(right_sum, 0),
            )

            return current_sum, current_best
        return helper(root)[1]