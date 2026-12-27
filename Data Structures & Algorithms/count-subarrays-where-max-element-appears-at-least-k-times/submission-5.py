class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        maximum = max(nums)
        n = 0
        i = 0
        result = 0

        for j, c in enumerate(nums):
            # first we add to consider every subarray that ends with nums[j]:
            n += c == maximum

            # for every nums[:j], theres gonna be more chances of maximum appearing more
            # so on every j, the range [0, i) is gonna be more and more allowing
            # increasingly expand i to the boundary of our property is still legal to count
            while n >= k:
                n -= nums[i] == maximum
                i += 1
            
            
            # count this boundary for each nums[j]
            result += i
        return result