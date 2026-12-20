import functools
class Solution:
    def checkValidString(self, s: str) -> bool:
        # this could be express as a recursion of possibilities
        # however, we can make improvements by finding obvious choices
        # this would be completely straightforward to solve but the stars make it hard
        # obvious decisions:
        # if more ( than ), whenever star is found we will use the stars to close the (
        # however, this evaluation must wait until the end of string
        # we can discard invalid otherwise

        # n_stars = 0
        # n_opened = 0

        # for c in s:
        #     if c == ")":
        #         if n_opened > 0:
        #             n_opened -= 1
        #         elif n_stars > 0:
        #             n_stars -= 1
        #         else:
        #             return False
        #     elif c == "(":
        #         n_opened += 1
        #     else:
        #         if n_opened > 0:
        #             n_opened -= 1
        #         else:
        #             n_stars += 1
        # return n_opened == 0

        # this is exactly where the decision trees wouldve found a solution rather than. because given a star, how to know
        # whether to use it as a whitespace or no
        @functools.cache
        def helper(starting_index, n_opened):
            for i in range(starting_index, len(s)):
                c = s[i]

                if c == "(":
                    n_opened += 1
                elif c == ")":
                    if n_opened == 0:
                        return False
                    n_opened -= 1
                else:
                    skip = helper(i + 1, n_opened)
                    take = helper(i + 1, n_opened - 1) if n_opened else False
                    take2 = helper(i + 1, n_opened + 1)
                    return skip or take or take2
            return n_opened == 0
        return helper(0, 0)
