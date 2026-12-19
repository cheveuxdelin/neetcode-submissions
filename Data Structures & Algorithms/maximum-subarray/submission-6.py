class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # kadane. greedy. every position would be the best subarray possible
        # from [0, i]
        # it builds from previous answers
        # but best answer at current position stays at the top
        # so its dp, linesweep, greedy.

        current = -sys.maxsize
        result = -sys.maxsize

        for num in nums:
            current = max(num, current + num)
            result = max(result, current)
        return result