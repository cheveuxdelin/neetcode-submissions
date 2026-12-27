class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        deque = collections.deque()
        result = []

        # its gonna be a monotonically decreasing deque
        # for each new index, we get rid of, from the left, of the stale element
        # and if the new element is >= than the "top", we get rid of the topmost element

        # window size is (i-k, i]
        # so new-old < k
        # eject when new-old >= k

        for i, c in enumerate(nums):
            # it can only be stale once
            if deque and i - deque[0][0] >= k:
                deque.popleft()

            while deque and deque[-1][1] <= c:
                deque.pop()

            deque.append((i, c))

            # we only start recording once we reach the length
            if i >= k-1:
                result.append(deque[0][1])
        return result 