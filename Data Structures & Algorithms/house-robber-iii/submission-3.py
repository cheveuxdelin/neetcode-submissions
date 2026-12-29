# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # every house can either be skipped or taken
        # but whenever you rob a house, its parent above must not be excluded
        # but there right there is two possible answers.
        # the score skipping current house and the score taking current house
        # a third case that is not so obvious: the score when you take each children's score
        # they are not touching, but that number shouldnt include the current node
        # so its 3 scores for each node

        # an empty node:
        # will have these 3 scores as 0
        # a single node: the answer doesnt have any spcecial case

        # now, whats our state? 2d, 3d?
        # minimum state we gotta manage to represent the problem
        # at least one of them has gotta be the bubbled result so that's one.
        # the second one should be the best score including that node
        # the third one should be the best score excluding that node
        # you really do need the 3 of them

        # no negatives
        #im believing that a result will always be an explicit or implicit fork.. does this change something?
        # no. because we are actually picking a subsequence
        # each state is a best answer from each strategy of picking so we need them

        # we only need two states, score excluding and score including

        def helper(current):
            if not current:
                return 0, 0

            l_excluding, l_including = helper(current.left)
            r_excluding, r_including = helper(current.right)

            current_excluding = max(l_excluding, l_including) + max(r_excluding, r_including)
            current_including = current.val + l_excluding + r_excluding

            return current_excluding, current_including
        return max(helper(root))





