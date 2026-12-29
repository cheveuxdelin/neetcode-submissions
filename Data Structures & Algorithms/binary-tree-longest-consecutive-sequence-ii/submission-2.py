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

        # it can only be decreasing or decreasing.. what should change? we caan keep another state, for when its increasing or decreasing
        # just like house robber type shit
        # its actually 4 tho

        # we can instead make two calls or something per each node but honestly, keeping as less parameters as possible and returning as much,
        # keeps the dp state as small as possibel broki

        def helper(current):
            if not current:
                return 0, 0, 0, 0
            
            left_length_decreasing, left_best_decreasing, left_length_increasing, left_best_increasing = helper(current.left)
            right_length_decreasing, right_best_decreasing, right_length_increasing, right_best_increasing = helper(current.right)

            current_length_decreasing = 1
            current_best_decreasing = 1
            current_length_increasing = 1
            current_best_increasing = 1

            if current.left:
                if current.left.val == current.val + 1:
                    current_length_decreasing = max(current_length_decreasing, 1 + left_length_decreasing)
                if current.left.val == current.val - 1:
                    current_length_increasing = max(current_length_increasing, 1 + left_length_increasing)
            if current.right:
                if current.right.val == current.val + 1:
                    current_length_decreasing = max(current_length_decreasing, 1 + right_length_decreasing)
                if current.right.val == current.val - 1:
                    current_length_increasing = max(current_length_increasing, 1 + right_length_increasing)

            through_me = current_length_increasing + current_length_decreasing - 1
            current_best_decreasing = max(through_me, left_best_decreasing, right_best_decreasing)
            current_best_increasing = max(through_me, left_best_increasing, right_best_increasing)
            
            return current_length_decreasing, current_best_decreasing, current_length_increasing, current_best_increasing
        
        result = helper(root)
        return max(result[1], result[3])
            

            
            