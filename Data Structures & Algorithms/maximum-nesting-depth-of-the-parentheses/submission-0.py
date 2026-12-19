class Solution:
    def maxDepth(self, s: str) -> int:
        depth = 0
        result = 0
        for c in s:
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
            result = max(result, depth)
        return result