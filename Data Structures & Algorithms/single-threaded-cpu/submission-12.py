class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # since we wanna count idle time, we want a t variable
        # order of ordering, from available times: shortest processing time first. smallest index is tie breaker
        # t will move on idle time and on when you process something
        
        result = []
        # (available_at, processing_time, i)
        backlog = collections.deque(sorted([(available_at, processing_time, i) for i, (available_at, processing_time) in enumerate(tasks)]))
        # (processing_time, i)
        heap = []
        t = 0

        while heap or backlog:
            # only if we dont have elements to process, we will skip time
            if not heap:
                t = max(t, backlog[0][0])
            
            while backlog and t >= backlog[0][0]:
                _, processing_time, i = backlog.popleft()
                heapq.heappush(heap, (processing_time, i))
            
            # now we have elements in the heap. lets pick the next one we will process
            processing_time, i = heapq.heappop(heap)
            result.append(i)
            # we update t withthe processing_time
            t += processing_time
            # and das it boe
        return result


        
