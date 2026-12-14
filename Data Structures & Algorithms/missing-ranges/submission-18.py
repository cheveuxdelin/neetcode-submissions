class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        if not nums:
            return [[lower, upper]]

        result = []

        # before nums to last
        if nums[0] > lower:
            result.append([lower, nums[0]-1])

        last = nums[0]
        for num in nums:
            if num - last > 1:
                result.append([last+1, num-1])
            last = num
        
        if last < upper:
            result.append([last+1, upper])
        return result