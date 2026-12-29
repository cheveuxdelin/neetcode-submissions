# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # this is something we can bubble up
        # its actually symmetric, top down or bottom up gives same answer
        # root is always present so lets just cut short-
        # actually theres nothing to cut short. we gotta look thru everything lol
        result = 0

        def helper(current, number):
            nonlocal result
            if current.val >= number:
                result += 1
            for child in current.left, current.right:
                if child:
                    helper(child, max(number, current.val))
        
        helper(root, root.val)
        return result
