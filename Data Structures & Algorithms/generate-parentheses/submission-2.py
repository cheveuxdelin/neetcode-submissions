class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # return all well form parenthesis from n
        #while number of lefts < n, we can add another one
        # and while there is more left than right, we can close it
        # both of this while respoecting the total length

        result = []
        current = []

        def helper(n_opened: int, n_closed: int):
            if n_closed == n:
                result.append("".join(current))
            else:
                # if we can still more
                if n_opened < n:
                    current.append("(")
                    helper(n_opened+1, n_closed)
                    current.pop()
                # if we are able to close one here
                if n_opened > n_closed:
                    current.append(")")
                    helper(n_opened, n_closed+1)
                    current.pop()
        helper(0, 0)
        return result