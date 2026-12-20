import bisect

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # we want to minimize k
        # to the lowest feasible value

        # if its 1 hour, we should be able to eat them all on each (right = max(piles))
        # if its many hours, infinite, minimum k could be 1

        left = 1
        right = max(piles)

        def feasible(k: int):
            return sum(math.ceil(pile/k) for pile in piles) <= h
        
        return 1 + bisect.bisect_left(range(left, right+1), True, key=feasible)
