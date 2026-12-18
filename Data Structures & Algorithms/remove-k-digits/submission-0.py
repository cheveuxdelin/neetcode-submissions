class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        #nondecreasing array!!!
        # we gotta make a calculation of length of 
        # len(num) - k
        # i think we gotta prefill with the targeted length!
        # or something like that
        # no..
        # i think just counting deletions wont really guarantee correctness
        # i have no way to prove for it
        
        # but we know that:
        # - on a popping, we absolutley do the number lower
        # but for example, 98213 
        # wait. we can guarantee since we are deleting the biggest at the left


        stack = []

        for n in num:
            while k > 0 and stack and int(n) < int(stack[-1]):
                stack.pop()
                k -= 1
            stack.append(n)
        
        while k and stack:
            if stack[0] > stack[-1]:
                stack.pop(0)
            else:
                stack.pop()
            k -= 1
            
        return "".join(stack).lstrip("0") or "0"