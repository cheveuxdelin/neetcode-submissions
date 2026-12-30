class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        result = []
        current = []
        counter = collections.Counter(nums)
        keys = list(sorted(counter.keys()))

        def helper():
            if len(current) == len(nums):
                result.append(current.copy())
            else:
                for k in keys:
                    if counter[k] > 0:
                        counter[k] -= 1
                        current.append(k)
                        helper()
                        counter[k] += 1
                        current.pop()
        helper()
        return result

