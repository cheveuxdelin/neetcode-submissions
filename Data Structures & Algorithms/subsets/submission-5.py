class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # we can handle both the duplicate subsets and make it faster actually by interating over unique elements
        nums2 = list(set(nums))
        result = []
        current = []

        # skip/take, thats it
        def helper(i: int):
            if i == len(nums2):
                result.append(current.copy())
            else:
                helper(i+1)
                current.append(nums2[i])
                helper(i+1)
                current.pop()
        helper(0)
        return result

