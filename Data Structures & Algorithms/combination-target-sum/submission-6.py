class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # all elements are distinct
        # we can use the same one as much as we want
        # all are positive
        current = []
        result = []

        def helper(i: int, current_sum: int):
            if current_sum == target:
                result.append(current.copy())
            else:
                for index in range(i, len(nums)):
                    if current_sum + nums[index] <= target:
                        current.append(nums[index])
                        helper(index, current_sum + nums[index])
                        current.pop()
        helper(0, 0)
        return result
