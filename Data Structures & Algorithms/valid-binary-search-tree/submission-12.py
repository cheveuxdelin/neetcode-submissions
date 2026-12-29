# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # we compare against a lower bound, upper bound, and check if the same happens with the children

        def helper(current: TreeNode | None, has_to_be_lower_than: int, has_to_be_higher_than: int) -> bool:
            if not current:
                return True
            if current.val >= has_to_be_lower_than  or current.val <= has_to_be_higher_than:
                return False
            
            left = helper(current.left, current.val, has_to_be_higher_than)
            right = helper(current.right, has_to_be_lower_than, current.val)

            return left and right


        return helper(root, sys.maxsize, -sys.maxsize)