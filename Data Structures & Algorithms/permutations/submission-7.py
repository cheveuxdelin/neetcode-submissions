class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # all possible permutations
        # means we need to be going back to the beginning of the array
        # skip/take would suck here because how.

        # completion would be to have them all
        # since they are unique we can just check for elements already used. had they not been unique we can check for indexes/counts

        used = set()
        current = []
        result = []

        def helper():
            if len(current) == len(nums):
                result.append(current.copy())
            else:
                for element in nums:
                    if element not in used:
                        used.add(element)
                        current.append(element)
                        helper()
                        used.discard(element)
                        current.pop()
        helper()
        return result