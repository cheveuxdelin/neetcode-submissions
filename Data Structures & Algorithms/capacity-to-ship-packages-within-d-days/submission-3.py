import bisect

class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # if infinite number of days, we carry each of them in one single day
        left = max(weights)
        # if only one day, we carry all of them at once
        right = sum(weights)

        def feasible(capacity: int):
            current_capacity = capacity
            i = 0

            for _ in range(days):
                while i < len(weights) and current_capacity - weights[i] >= 0:
                    current_capacity -= weights[i]
                    i += 1
                if i == len(weights):
                    return True
                current_capacity = capacity
            return False
        
        # while left < right:
        #     mid = (left + right) // 2
        #     if feasible(mid):
        #         right = mid
        #     else:
        #         left = mid + 1
        # return left
        return left + bisect.bisect_left(range(left, right), True, key=feasible)




