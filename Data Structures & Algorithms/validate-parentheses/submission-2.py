class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matches = {
            ")": "(",
            "]": "[",
            "}": "{",
        }

        for c in s:
            if c in matches:
                if not stack or matches[c] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(c)
        return not stack