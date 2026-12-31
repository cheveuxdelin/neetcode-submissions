class Solution:
    def constrainedSubsetSum(self, nums: List[int], k: int) -> int:
        # subsequence, nonempty
        # difference between all elements must be at most k
        # we can just keep track of max and min for that since they tell us all we need
        # okay. stop. its subsequence so i dont know if this is right for it
        # subsequences are NOT good for sliding windows
        # im feeling that a solution space binary search could kill this
        # but is the best solution to do? how to know which to pick?
        # not that good solution now that we think about it
        # but WAIT. its actually differences of indexes. so you cant pick a number far away
        # i still dont see a sliding window too much. but i do see now that its a fixed size window
        # you can only look back to elements that are (i-k-1,i], that abs(j-i) <= k
        # what do you do with that information? you're just avoiding to do a n**2
        # because you're basically doing a dp problem. from a position i, which position before me is good to be coming from?
        # and accumulate
        # how do i store the solution? it will be the last element in the deque.

        # big correction. deque needs to be monotonically decreasing, thats because you can only be coming from one. you dont
        # accumulate. you compute which is the one to be coming from
        # but how de fuh do you compute the best number
        # what are we decreasing on??????

        # [index, best_from_here]
        deque = collections.deque()
        result = nums[0]

        for j, c in enumerate(nums):
            # lets get rid of the ugly ones we cannot eat
            while deque and j - deque[0][0] > k:
                deque.popleft()

            best_so_far = max(c, c+deque[0][1] if deque else c)
            result = max(result, best_so_far)
            
            while deque and best_so_far >= deque[-1][1]:
                deque.pop()
            
            deque.append((j, best_so_far))
        
        return result
