# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # this is not hard at all.
        # just keep a counter of the offset you go left right and group them on a dict
        # and then sort, twice
        # we need to keep track of the tiebreaker within the node
        # we need to keep track of if it came from left or right
        # left takes precedence "the node that appears to the left should come before the other."
        # a -1, 1 will completely suffice or anything bro, False True

        # the vertical order is already coming from a level order traversal
        # so the only order that is missing is to record whether they come from left or right

        if not root:
            return []

        d = collections.defaultdict(list)
        # [vertical_index, came_from_right, node]
        current = [(0, False, root)]

        while current:
            for vertical_index, _, node in current:
                d[vertical_index].append(node.val)
            
            next_iteration = []

            for vertical_index, _, node in current:
                if node.left:
                    next_iteration.append((vertical_index - 1, True, node.left))
                if node.right:
                    next_iteration.append((vertical_index + 1, False, node.right))
            current = next_iteration
        
        # we collected them all, now we just sort by the dictionary values by the keys
        sorted_items = sorted(d.items(), key=lambda x: x[0])
        return [arr for _, arr in sorted_items]


