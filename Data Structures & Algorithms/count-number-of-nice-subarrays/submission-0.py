class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        def lol(meow):
            # we keep track of how many odd
            n_odd = 0
            i = 0
            result = 0

            for j, c in enumerate(nums):
                # we create this new decision tree wher nums[j] is the last item
                n_odd += c % 2

                # while we have more than required
                while n_odd > meow:
                    n_odd -= nums[i] % 2
                    i += 1
                
                result += j-i+1 
                # nothing to do here???
            return result
        
        return lol(k) - lol(k-1)
