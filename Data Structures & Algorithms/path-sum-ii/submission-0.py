# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        # NEGATIVES
        # FROM ROOT TO LEAF!
        # TOP DOWN
        # we want to finish on leaf nodes so lets manage the null root separately, since function wont touch None
        if not root:
            return []

        result = []
        current = [root]

        def helper(node, current_sum):
            if not node.left and not node.right:
                if current_sum == targetSum:
                    result.append([n.val for n in current])
            else:
                for child in node.left, node.right:
                    if child:
                        current.append(child)
                        helper(child, current_sum+child.val)
                        current.pop()
        helper(root, root.val)
        return result

