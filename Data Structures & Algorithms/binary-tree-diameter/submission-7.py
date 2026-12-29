# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # it does not have to come from the root
        # it reads as we should bubble up an answer
        # you'rec counting the number of edges, not the number of nodes
        # an empty tree has 0 edges
        # a single node tree has 0 edges
        # a 2 node tree has 1
        # a 3 node, 2
        # so its n_nodes_in_path-1
        # find the node that has the most edges path and return number of edges
        # we need to either bubble up the best answer so far or keep a nonlocal variable

        def helper(current):
            if not current:
                return 0, 0
            
            left_depth, left_best_answer = helper(current.left)
            right_depth, right_best_answer = helper(current.right)

            current_depth = max(left_depth, right_depth) + 1
            current_answer = left_depth + right_depth
            current_best_answer = max(left_best_answer, right_best_answer,  current_answer)
            return current_depth, current_best_answer
        return helper(root)[1]
            