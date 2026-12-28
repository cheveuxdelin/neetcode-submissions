class Solution:
    def constrainedSubsetSum(self, nums: List[int], k: int) -> int:
        # SUBSEQUENCE
        # gotta be at <= k difference of indexes
        # its dp, with a max that can be overwritten. so the window of where you look for answers can get smaller
        # a pattern is solidified ass exclusive: dp wtih deque as answers to check
        # so instead of checking to the starat of the array always, we just check for answers that overwrite these ones

        # now when do they get invalid? i think never. but they can be thrown out by a better answer
        # so we pop from the left to overwrite an answer, only if its better and valid
        # and from the right, we just eat i guess

        # correction. at most means no more than
        # so we need to keep a window of max size k.
        # that makes elements on the left invalid when i-old > k, so window is (i-k,i]
        deque = collections.deque([(0, nums[0])])
        result = nums[0]
        
        for i, c in enumerate(nums[1:], start=1):
            while deque and i - deque[0][0] > k:
                deque.popleft()

            # now that we have a window of at most k elements, all of them are valid. we get the one on the left
            # why? deque is storing best ANSWER so far. so thats why. its clearly a dp
            # and we keep the monotocity by updating the top
            current_answer = max(c, c + deque[0][1] if deque else 0)
            result = max(result, current_answer)

            while deque and current_answer >= deque[-1][1]:
                deque.pop()
            deque.append((i, current_answer))
        
        # we return the last index appended result!
        # and actually, since we can skip elements, we should take that into account
        return result