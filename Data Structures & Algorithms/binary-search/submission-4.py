import bisect

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        position = bisect.bisect_left(nums, target)

        if position == len(nums) or nums[position] != target:
            return -1
        return position