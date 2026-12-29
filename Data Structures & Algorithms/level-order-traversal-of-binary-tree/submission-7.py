# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # recursion is bad here
        # because we want to reflect a bfs.
        # so lets just append for each level

        if not root:
            return []

        result = []
        current = [root]

        while current:
            next_iteration = []
            result.append([node.val for node in current])

            for node in current:
                for child in (node.left, node.right):
                    if child:
                        next_iteration.append(child)
            current = next_iteration
        return result
