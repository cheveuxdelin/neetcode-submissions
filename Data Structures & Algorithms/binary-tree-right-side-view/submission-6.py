# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        
        result = []
        current = [root]

        while current:
            result.append(current[-1].val)
            next_iteration = []

            for node in current:
                for child in (node.left, node.right):
                    if child:
                        next_iteration.append(child)
            current = next_iteration
        return result
