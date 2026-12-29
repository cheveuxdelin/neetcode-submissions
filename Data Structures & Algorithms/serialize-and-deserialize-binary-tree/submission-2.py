# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# thoguhts?
# a plain level order traversal falls short for explaining the tree. however, we can indeed serialize
# the node val,left,right and that is really enough for the needed information. we have levels, and relationships between them
# is it a lazy solution? yes, but it will get me past the interview.

import json

class Codec:
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "[]"

        levels = []
        current = [root]

        while current:
            levels.append(
                [
                    [
                        id(node),
                        node.val,
                        id(node.left) if node.left else None,
                        id(node.right) if node.right else None,
                    ]
                    for node in current
                ]
            )
            next_iteration = []

            for node in current:
                for child in node.left, node.right:
                    if child:
                        next_iteration.append(child)
            current = next_iteration
        
        return json.dumps(levels)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        levels = json.loads(data)
        if not levels:
            return None

        # lets first create all nodes
        d = {}
        
        for level in levels:
            for node in level:
                d[node[0]] = TreeNode(node[1])
        
        # now we have all references. lets just link them
        for level in levels:
            for node in level:
                d[node[0]].left = d.get(node[2], None)
                d[node[0]].right = d.get(node[3], None)
        
        return d[levels[0][0][0]]



