class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # (-number, index)
        heap = []
        result = []

        # current valid index is (i-k, i]
        # j-i >= 3

        for i, num in enumerate(nums):
            heapq.heappush(heap, (-num, i))

            # we eject while
            while heap and i-heap[0][1] >= k:
                heapq.heappop(heap)
            # we start getting results after i >= k-1
            if i >= k-1:
                result.append(-heap[0][0])
        return result