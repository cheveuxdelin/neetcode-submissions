class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        stack = []
        current_set = set()
        last_indexes = {}

        for i, c in enumerate(s):
            last_indexes[c] = i
        
        for i, c in enumerate(s):
            if c in current_set:
                continue
            
            while stack and c <= stack[-1] and last_indexes[stack[-1]] >= i:
                current_set.discard(stack.pop())
            stack.append(c)
            current_set.add(c)
        
        return "".join(stack)