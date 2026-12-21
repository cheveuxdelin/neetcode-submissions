class Solution:
    def minimumSize(self, nums: List[int], maxOperations: int) -> int:
        # heap is completely wrong. halving does not lead to best result
        # and i was lazy to think through it
        # this is also being able to be solved by search space binary search

        # feasible would mean we can convert all balls into >= size
        def feasible(size: int):
            needed = 0
            for num in nums:
                needed += (num-1) // size
            return needed <= maxOperations
        
        # with infinite n_operations, we can make all bags be one
        left = 1
        # with 0 operations, we can only guarantee that it will be at least as large as min bag
        right = max(nums)

        while left < right:
            mid = (left + right) // 2
            if feasible(mid):
                right = mid
            else:
                left = mid+1
        return left

