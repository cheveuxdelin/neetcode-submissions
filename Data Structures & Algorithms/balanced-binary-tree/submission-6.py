# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # left and right subrees from a given root shouldnt differ in height by more than 1
        # clear bottom up needed in order to be optimal
        # for a given node, get both heights (depths), and make sure they are good
        # bubble this up and return the answer from root, bubbled from all the sub answers
        # empty tree is good. its height/depth is zero

        def helper(current):
            if not current:
                return 0, True
            
            left_height, left_is_valid = helper(current.left)
            right_height, right_is_valid = helper(current.right)

            current_height = max(left_height, right_height) + 1
            current_is_valid = left_is_valid and right_is_valid and abs(left_height - right_height) <= 1

            return current_height, current_is_valid
        return helper(root)[1]