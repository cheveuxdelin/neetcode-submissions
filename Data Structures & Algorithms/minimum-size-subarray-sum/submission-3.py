class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # minimal length of subarray whose sum >= target sounds like search space bs
        # but honestly, we can do a sliding window and check all possible ones.
        # store the minimal

        i = 0
        current_sum = 0
        minimal_length = sys.maxsize

        for j in range(len(nums)):
            current_sum += nums[j]

            # minimal array that includes nums[j]
            while current_sum - nums[i] >= target:
                current_sum -= nums[i]
                i += 1
            # minimal VALID candidate
            if current_sum >= target:
                minimal_length = min(minimal_length, j-i+1)
        return 0 if minimal_length == sys.maxsize else minimal_length

