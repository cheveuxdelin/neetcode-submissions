class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        for p in filter(bool, path.split("/")):
            if p == "..":
                if stack:
                    stack.pop()
            elif p != ".":
                stack.append(p)
        return "/"+"/".join(stack)