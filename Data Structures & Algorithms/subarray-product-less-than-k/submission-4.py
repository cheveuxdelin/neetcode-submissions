class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        if k <= 1:
            return 0
        # for each window that has nums[i] as last element
        # we expand until we hit an invalid subarray (product is > k)
        # then, all of the subarrays there would be valid.

        # to count number of subarrays? summation 

        i = 0
        current = 1
        result = 0

        for j, c in enumerate(nums):
            current *= c

            while current >= k:
                current //= nums[i]
                i += 1
            result += j-i+1
        return result
