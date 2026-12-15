class Solution:
    def smallestChair(self, times: List[List[int]], targetFriend: int) -> int:
        # we need a heap to know the smallest numbered chair, no question.
        # [chair_id]
        heap_available = []
        # [available_at, chair_id]
        heap_cooldown = []

        times = list(enumerate(times))
        times.sort(key=lambda x: x[1])

        print(times)


        for original_index, (start, end) in times:
            while heap_cooldown and heap_cooldown[0][0] <= start:
                heapq.heappush(heap_available, heapq.heappop(heap_cooldown)[1])

            target_chair = heapq.heappop(heap_available) if heap_available else len(heap_cooldown)
            
            if original_index == targetFriend:
                return target_chair
            
            heapq.heappush(heap_cooldown, (end, target_chair))


            

                