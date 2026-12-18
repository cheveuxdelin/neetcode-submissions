class Solution:
    def removeStars(self, s: str) -> str:
        # no need for a stack
        # lets just handle this in reverse iteration
        n_stars = 0
        result = []

        for c in reversed(s):
            if c == "*":
                n_stars += 1
            elif n_stars > 0:
                n_stars -= 1
            else:
                result.append(c)
        return "".join(reversed(result))