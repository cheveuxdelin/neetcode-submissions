class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_position = 0

        for i, jump_distance in enumerate(nums):
            if max_position >= i:
                max_position = max(max_position, i+jump_distance)
        return max_position >= len(nums)-1
        