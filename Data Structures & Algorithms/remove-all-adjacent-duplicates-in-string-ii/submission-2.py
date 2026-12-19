class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []

        for c in s:
            if stack and stack[-1][0] == c:
                stack.append((c, stack[-1][1]+1))
                if stack[-1][1] == k:
                    for _ in range(k):
                        stack.pop()
            else:
                stack.append((c, 1))
        return "".join(entry[0] for entry in stack)