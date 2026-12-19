class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        stack = []

        for c in s:
            if c == "(":
                stack.append("(")
            elif stack[-1] == "(":
                stack[-1] = 1
            else:
                n = 0
                while stack[-1] != "(":
                    n += stack.pop()*2
                stack[-1] = n
        return sum(stack)
                