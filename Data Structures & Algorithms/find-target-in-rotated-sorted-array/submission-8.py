class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # on the most general sense, on binary search, you only need to know
        # which part to discard. it does not need to be sorted. although it helps lol
        # here we can dsicern which to discard on this rule:
        # on every partition point, one side will be sorted
        # if our element is within the sorted range. the answer is there. ok. if its not within the range
        # then it MUST be within the unsorted range
        # we just know boe

        # so we HAVE to find which side is sorted as first step
        # second step is check if within sorted range

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] < nums[right]:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid
            else:
                if nums[left] <= target <= nums[mid]:
                    right = mid
                else:
                    left = mid + 1

        result = left if left < len(nums) and nums[left] == target else -1
        return result
