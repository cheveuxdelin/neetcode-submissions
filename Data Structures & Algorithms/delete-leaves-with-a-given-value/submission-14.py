# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        # the trick here is that, once a leaf is removed, it convert their parents into leaves
        # this could end up killing a whole tree
        # so we need to bring that information up
        # whether a child is either removed, or none, under a same condition
        # thats really all we need to return? think so

        def helper(current):
            if not current:
                return True
            
            left = helper(current.left)
            right = helper(current.right)
            # we schedule deletion as a leaf
            if left and right and current.val == target:
                return True
            
            # we handle deletion as a parent of a leaf
            if left:
                current.left = None
            if right:
                current.right = None
            return False
        
        result = helper(root)
        return None if result else root
