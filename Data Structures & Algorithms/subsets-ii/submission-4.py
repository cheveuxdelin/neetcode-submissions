class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # no duplicate subsets, 
        # but numbers repeat
        # we just have to start on unique items
        # how do we do that
        nums.sort()
        result = []
        current = []

        def helper(i: int):
            result.append(current.copy())

            for index in range(i, len(nums)):
                if index > i and nums[index] == nums[index-1]:
                    continue
                current.append(nums[index])
                helper(index+1)
                current.pop()
        helper(0)
        return result
