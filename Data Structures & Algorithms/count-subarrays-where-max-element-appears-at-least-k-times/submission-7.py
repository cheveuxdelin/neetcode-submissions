class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        # count number of subarrays that contain at least k ocurrences of max(nums)
        # how?
        # i dont remember. but lets think it thru. nums[j] will be the one updating our number of k's
        # the further it goes, the more target we have
        # [2,1,2,2,2]
        # honestly i dont rembme--- wait i remember, ish
        # what does i track? i really dont wanna take hints on this
        # i dont wanna shrink too soon. its not a longest or at most or anything like that
        # but a crazy solution would be to count the number of subarrays that have at most count(max(num))
        # and have a second call that substracts that number by having at most k-1
        # whatever. this idea will work. lets just do it
        target = max(nums)
        count = nums.count(target)

        # number of subarrays that have at most k max(number)
        def helper(k2: int):
            i = 0
            result = 0
            n = 0

            for j, c in enumerate(nums):
                n += c == target
                
                while n > k2:
                    n -= nums[i] == target
                    i += 1
                
                # for every subarray within the range that ends at nums[j]
                result += j-i+1
            return result

        # number of subarrays is summation
        
        return (len(nums)*(len(nums)+1))//2 - helper(k-1)
        # why k-1 tho
