class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        maxs = collections.deque()
        mins = collections.deque()
        result = 0
        i = 0

        for j, c in enumerate(nums):
            while maxs and maxs[-1][1] <= c:
                maxs.pop()
            maxs.append((j, c))

            while mins and mins[-1][1] >= c:
                mins.pop()
            mins.append((j, c))

            # while invalid
            while maxs[0][1] - mins[0][1] > limit:
                i += 1
                if maxs[0][0] < i:
                    maxs.popleft()
                if mins[0][0] < i:
                    mins.popleft()

            result = max(result, j - i + 1)
        return result