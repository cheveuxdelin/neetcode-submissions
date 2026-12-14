class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        # we really need to simulate the process
        # a heap is obvious because the lower number room is the want we want to use
        # lets keep count of each meeting where was it taken

        heap = [i for i in range(n)]
        # this will store the next available meetings by [available_by, room_id]
        cooldown = []
        counter = [0] * n

        # we also need sort the meetings by start time
        meetings.sort()

        for meeting in meetings:
            while cooldown and cooldown[0][0] <= meeting[0]:
                heapq.heappush(heap, heapq.heappop(cooldown)[1])
            
            # if no meeting is yet available,lets move forward in time
            # but ONLY if
            actual_start = meeting[0]
            if not heap:
                free_at, room_id = heapq.heappop(cooldown)
                heapq.heappush(heap, room_id)
                actual_start = free_at
            
            # now we are sure to have a single available room. we take it
            room_to_use = heapq.heappop(heap)
            counter[room_to_use] += 1
            # lets add it to cooldown now
            heapq.heappush(cooldown, (actual_start + (meeting[1]-meeting[0]), room_to_use))
        return counter.index(max(counter))
        
