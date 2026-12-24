class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        # obvious choice: heap. get them in as key being the difference
        # thats n log n, you dont even need a heap
        # but you can keep a fixed size heap that would actually make the complexity better than sorting
        # im curious how would a "sliding window" of pointers beat this heap

        # min heap or max heap? when you want k closest elements, you use maxheap
        # because when heap goes out of size, the furthermost element is the one ejected
        # you just gotta sort the end tho

        heap = []

        for num in arr:
            heapq.heappush(heap, (-abs(num-x), -num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        elements = [(-a, -b) for a, b in heap]
        return [element[1] for element in sorted(elements, key=lambda x: x[1])]
            