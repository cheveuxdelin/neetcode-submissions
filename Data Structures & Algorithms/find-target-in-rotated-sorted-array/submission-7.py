class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # we will differ how we look for the element depending on the side it is
        # every index will make a sorted side and the messy side
        # the sorted side is essentially a range we can check now
        # if its not within the range, we just know its in the messy side

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target and target <= nums[mid]:
                    right = mid
                else:
                    left = mid + 1
            else:
                if nums[mid] <= target and target <= nums[right]:
                    left = mid
                else:
                    right = mid - 1

        if nums[left] == target:
            return left
        return -1
