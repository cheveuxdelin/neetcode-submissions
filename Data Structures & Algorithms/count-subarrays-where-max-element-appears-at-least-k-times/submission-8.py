class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        i = 0
        result = 0
        target = max(nums)
        n = 0
        for j, c in enumerate(nums):
            n += c == target

            while n >= k:
                n -= nums[i] == target
                i += 1

            result += i
        return result