class Solution:
    def findMin(self, nums: List[int]) -> int:
        # the key insight is.
        # lets discern whcih side partitioned by mid is ordered
        # if nums[left] < nums[mid]: left side is ordered
        # if nums[right] > nums[mid]: right side is ordered

        4,5,6,1,2,3
        5,6,1,2,3,4
        6,1,2,3,4,5

        # since we look for the minimum, element will not be in the increasing side
        # unless its the element we are at right now
        # this means we will always favour the unordered side 

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[right]:
                right = mid
            else:
                left = left + 1
        return nums[left]