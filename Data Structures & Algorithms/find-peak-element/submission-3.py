class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        # lets just handle on the side the edge cases because lol
        # this also handles empty array, and completely sorted array

        # now that we know that the peak is outside of the edges, lets think.
        # there is absolutely no sorting at all.

        # is there a way to know which way to discard which end?
        # lets say its sorted (no guarantee.) WE KNOW, there will be no peak
        # on a sorted side. thats how we know where to discard.
        # if two sides are sorted, this is not a problem. two sides have peak.

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[mid+1]:
                right = mid
            else:
                left = mid + 1
        return left
                

