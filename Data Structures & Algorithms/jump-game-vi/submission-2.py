import itertools
class Solution:
    def maxResult(self, nums: List[int], k: int) -> int:    
        # the score is accumuluated from the values of where you land, not the length of the jump
        # and we want to maximize the score. which would mean at first sight, the most jumps possible?
        # but doing so might get eaten up by negatives, so we want to avoid negatives as possible
        # so jump as little as possible on negatives and as much as possible on positives
        # in a naive way of saying it. but jumping as big as possible might make you miss the optimal way
        # i think a  better rule is to jump to, within range k, to the smallest negative
        # and within range k, to the biggest positive
        # lets just get the first naive solution where we scan within a range, no monotonic deques yet
        # just noticing that we always just want to jump to the max number. no need for two arrays or something
        # but on tie of values, we do want to untie from the one thats furthest
        # i feel like this wont resolve but whatever lets fail and learn

        # this does not work. the most simple solution is, given nums[j], which one should i have come from?
        # so we do dp


        # dp = [-sys.maxsize] * len(nums)
        # dp[0] = nums[0]

        # for j in range(1, len(nums)):
        #     for i in range(max(0, (j-k)), j):
        #         dp[j] = max(dp[j], nums[j] + dp[i])
        # return dp[-1]

        # since we just kepe track of current maximums, we can use a deque

        deque = collections.deque([(0, nums[0])])

        for i, num in enumerate(nums[1:], start=1):
            # we need to eject the ones we cannot jump from anymore, thats something i do understand!
            # range of valid origins is (i-k,i]
            while deque and i - deque[0][0] > k:
                deque.popleft()
            
            # now, the maximum element (maximum score), should be at the leftmost part, since is monotonically decreasing
            # there's always gonna be 1 element tbh so no need to check on that
            current_score = deque[0][1] + num
            # we put the new score into the monotonically decreasing best score
            while deque and current_score >= deque[-1][1]:
                deque.pop()
            # append the new element to the deque records
            deque.append((i, current_score))
        
        # and, we actually want the last element on the right! becasue that is the last index
        return deque[-1][1]






            

