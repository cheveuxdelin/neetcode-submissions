import bisect

class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        # largest sum of any subarray is minimized
        # find the minimum feasible sum(subarray)
        # the first sum that works. second sum that works is the second best solution and so on
        # bisect left

        # k = len(nums), at least as big as the biggest element
        left = max(nums)
        # k = 1, we need to fit them all
        right = sum(nums)

        def feasible(x: int):
            current = 0
            i = 0
            for _ in range(k):
                while i < len(nums) and current + nums[i] <= x:
                    current += nums[i]
                    i += 1
                if i == len(nums):
                    return True
                current = 0
            return False
        

        #search_space = range(left, right+1)
        #return search_space[bisect.bisect_left(search_space, True, key=feasible)]

        while left < right:
            mid = (left + right) // 2
            if feasible(mid):
                right = mid
            else:
                left = mid + 1
        return left 
            