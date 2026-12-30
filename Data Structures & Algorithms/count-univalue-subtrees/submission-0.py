# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def countUnivalSubtrees(self, root: Optional[TreeNode]) -> int:
        # return number of subtrees that have all the same value within root
        # easy explanation, we gotta bubble up since we fork
        # state: we gotta be accumulating.
        # all leaf nodes are good,once that happens, we need to cut leaf to node paths once they dont share the same number
        # and we can only go up in value if we have the two booleans from each tree.
        # so we need: is_valid, and n_collected 
        # lets go

        def helper(current):
            if not current:
                return True, 0
            
            left_valid, left_amount = helper(current.left)
            right_valid, right_amount = helper(current.right)

            current_valid = left_valid and right_valid and (current.left is None or current.left.val == current.val) and (current.right is None or current.right.val == current.val)
            current_amount = left_amount + right_amount + current_valid

            return current_valid, current_amount
        return helper(root)[1]