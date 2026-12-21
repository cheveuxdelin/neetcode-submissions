import bisect
class Solution:
    def maxLength(self, ribbons: List[int], k: int) -> int:
        # using at least k cuts (optimized answer would mean using k cuts)
        # find the max length x that makes you collect k ribbons for all of them match x

        # max length number possible shared by k ribbons

        # infinite cuts possible
        # if we focus on cutting the largest one always to maximized length,
        # maximized by searching on solution space
        # we will succeed no question
        # we dont even need to focus on the largest one but it wil lead us to answer faster

        # now, only way its not possible answer is if k > sum(ribbons)
        if k > sum(ribbons):
            return 0

        def feasible(length: int):
            return sum(math.floor(ribbon / length) for ribbon in ribbons) >= k

        #solution_space = range(1, max(ribbons))

        # we want the largest x
        # that is, bisect_right - 1
        # first one that fails == (last one that succeeds) - 1
        #position =  bisect.bisect_right(solution_space, True, key=feasible)-1
        #return solution_space[position]

        left = 1
        right = max(ribbons)
        while left < right:
            mid = (left + right) // 2
            if not feasible(mid+1):
                right = mid
            else:
                left = mid + 1
        return left


