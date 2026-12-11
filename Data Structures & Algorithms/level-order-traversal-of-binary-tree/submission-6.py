# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        result = []
        current_iteration = [root]

        while current_iteration:
            result.append([element.val for element in current_iteration])
            next_iteration = []

            for element in current_iteration:
                if element.left:
                    next_iteration.append(element.left)
                if element.right:
                    next_iteration.append(element.right)
            current_iteration = next_iteration
        return result
            