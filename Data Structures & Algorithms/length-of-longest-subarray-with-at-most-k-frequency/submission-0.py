class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        # longest subarray pattern
        # we keep track of all possible subarrays that end at each i in the loop
        # we shrink until valid
        # we keep the first valid one
        i = 0
        d = collections.defaultdict(int)
        nums_with_more_than_k = 0
        longest_length = 0

        for j, c in enumerate(nums):
            if d[c] == k:
                nums_with_more_than_k += 1
            d[c] += 1

            # prune while invalid
            while nums_with_more_than_k > 0:
                d[nums[i]] -= 1
                if d[nums[i]] == k:
                    nums_with_more_than_k -= 1
                i += 1

            # now its valid. the loop above will kill all arrays bigger than k. until a hard limit 1 if k == 1
            # so safe to append always
            # this mins there's always a solution
            longest_length = max(longest_length, j-i+1)
        return longest_length

