class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        # hmmm
        # i know its a sliding window
        # and the validity of a window is if they have k odd elements
        # but we can't just push from the left blindly since numbers on the left leaving can be odd or even
        # and its not longest/shortest/etc
        # given every subarray that ends at position j
        # we can count how many subarrays have k odd elements
        # that would be, given we reach k elements, how many elements we can push from the left until we are k-1 again
        # im like 30% sure it can work, but idk
        # once again, we are wrong lol
        # we are pushing too soon, we can keep appending with the same number of odds provided it doesnt change
        # oh my god will i need a hint this is so embarassing

        # coming back to what i know (cheatcode)
        # if we do n_that_have_at_most_k - n_that_have_at_most_k-1
        # we will magically get the number that have exactly k as difference

        # ok its time to get help

        def helper(k2):
            i = 0
            result = 0
            n = 0

            for j, c in enumerate(nums):
                # we record our current
                n += c % 2

                while n > k2:
                    n -= nums[i] % 2
                    i += 1

                result += j-i+1
            return result

        return helper(k) - helper(k-1)
