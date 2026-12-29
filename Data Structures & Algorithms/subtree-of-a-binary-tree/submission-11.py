# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def is_same_tree(self, a, b):
        if not a and not b:
            return True
        if not a or not b:
            return False
        return a.val == b.val and self.is_same_tree(a.left, b.left) and self.is_same_tree(a.right, b.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # for each element in root, we check if that subtree is same tree
        # so we traverse and check for this same tree at the same time
        # so two functions need to be happening at the same time, they cant share pointers
        # if the root is None and subroot is, it doesnt work.
        # if subroot isnt None but subroot Is? it depends on what we decide here to coutn as valid, but lets say its valid
        if root and not subRoot:
            return True
        if not root and subRoot:
            return False
        
        return self.is_same_tree(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)