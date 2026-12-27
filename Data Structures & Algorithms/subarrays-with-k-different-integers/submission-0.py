class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        # we look for the number of subarrays where number of different ints is k
        # we compute subarrays for each new ending point
        # once again, not all the subarrays within a subarray are valid,
        # so lets compute it as AT MOST
        # and get the difference. same as last time

        def compute(k):
            i = 0
            # we need this in order to keep track of repeated ones bro
            d = collections.defaultdict(int)
            result = 0

            for j, c in enumerate(nums):
                # we add before anything
                d[c] += 1

                # now we make it valid
                while len(d) > k:
                    d[nums[i]] -= 1
                    if d[nums[i]] == 0:
                        d.pop(nums[i])
                    i += 1
                result += j-i+1
            return result
        
        return compute(k) - compute(k-1)
                
                

