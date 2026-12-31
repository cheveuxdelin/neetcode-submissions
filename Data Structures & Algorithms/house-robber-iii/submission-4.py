# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # each house makes a decision. skip myself or take myself
        # theres a result which is the summation of all collective decisions that make the most amount of money
        # since the solution can be below me, i need to bubble up a possible answer
        # as well as computing my own answer
        # a nodes own answer can be either from skipping myself and take the childrens decisions
        # or taking myself and taking both of the childrens result when being excluded
        # thats tree states
        # empty node gives 0,0,0
        # its actually two states pookie? the best summation of either 2 cases
        # i dont see a fit or a need for a third case rn boe
        # maybe to bubble up a best answer and thats really why
        # im debating in my head if these 2 states represent this possible third bc what

        def helper(current: Optional[TreeNode]):
            if not current:
                return 0, 0

            left_excluding, left_including = helper(current.left)
            right_excluding, right_including = helper(current.right)

            current_excluding = max(left_excluding, left_including) + max(right_excluding, right_including)
            current_including = current.val + left_excluding + right_excluding

            return current_excluding, current_including
        return max(helper(root))

