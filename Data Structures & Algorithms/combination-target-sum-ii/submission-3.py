class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # each element from candidates may be chosen at most once
        # but there are duplicates
        # although we also want to avoid duplicate combinations
        # lets make the search space smaller by converting into a dict
        # actually that may be doing getting rid of duplicate combinations hard lol
        # we lose our matter of distinction for whenever we already pick the first one on an iteration
        # honestly we could have a boolean ingrained into the loop and come back to the counter idea since a smaller search space
        # drastically drastically will make thesolution n go down


        # no negatives again
        candidates.sort()
        current = []
        result = []

        def helper(i, current_sum):
            if current_sum == target:
                result.append(current.copy())
            else:
                for index in range(i, len(candidates)):
                    if index > i and candidates[index] == candidates[index-1]:
                        continue
                    if current_sum + candidates[index] <= target:
                        current.append(candidates[index])
                        helper(index+1, current_sum + candidates[index])
                        current.pop()
        helper(0, 0)
        return result