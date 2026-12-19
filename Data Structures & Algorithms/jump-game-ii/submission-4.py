class Solution:
    def jump(self, nums: List[int]) -> int:
        # now we dont just answer whether yes/no
        # we provide the size of the subset of best jumps
        # outside of tracking maximum windows of jumps, i have no other reasoning
        # to how else to solve it

        i = 0
        j = 0
        n = 0

        while j < len(nums) - 1:
            best_next_limit = j
            for current in range(i, j+1):
                best_next_limit = max(best_next_limit, current+nums[current])
            i = j+1
            j = best_next_limit
            n += 1
        return n
        
        