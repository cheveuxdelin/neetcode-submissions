class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        # we need to compute maximum length of every subarray ending at j, that the maximum difference (max_number - min_number)
        # is less than or equal to limit
        # so we keep track of maximums and minimums independently
        maxs = collections.deque()
        mins = collections.deque()
        i = 0
        result = 0
        for j, c in enumerate(nums):
            # let's update the monotonicity
            while maxs and c >= maxs[-1][1]:
                maxs.pop()
            while mins and c <= mins[-1][1]:
                mins.pop()
            # update the record
            maxs.append((j, c))
            mins.append((j, c))

            # compute the current local result and contribute it to the global
            while maxs[0][1] - mins[0][1] > limit:
                if maxs[0][0] == i:
                    maxs.popleft()
                if mins[0][0] == i:
                    mins.popleft()
                i += 1
            
            result = max(result, j-i+1)
        return result