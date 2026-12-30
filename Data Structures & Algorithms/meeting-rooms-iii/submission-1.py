class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        # half closed intervals
        # all starts are unique
        # the lowest unused meeting room number is prioritized (heap)
        # if no rooms available, we wait until one is free
        # we need to keep count of how many times a room was used
        # since there's smart priority, a heap is best way to do it
        # and we need to keep track of cooldowns with a queue

        # im just noticing that we might also want the cooldowns to be a second heap?
        # because end times gotta be sorted too for this to make sense
        # so ill change it from a deque to another heap

        # room_id
        heap = list(range(n))
        heapq.heapify(heap)
        # (available_at, room_id)
        ending_times = []
        result = [0] * n

        # we want to go by start time so that what we do makes sense, in a timeline matter
        meetings.sort()
        t = 0

        for start_time, end_time in meetings:
            t = max(t, start_time)
            # we will skip time here in order to get available meetings into the heap
            # only if needed
            if not heap:
                t = max(t, ending_times[0][0]) 

            while ending_times and t >= ending_times[0][0]:
                heapq.heappush(heap, heapq.heappop(ending_times)[1])

            # now we are able to just pick the next meeting room for the current iteration no problem
            room_picked = heapq.heappop(heap)
            result[room_picked] += 1

            # we queue it back carefully. the ending time is already when its deocuppied, "deocuppied by", so we can
            # just append without looking tiwce
            heapq.heappush(ending_times, (t + end_time - start_time, room_picked))

        # are we doing bad in ignoring start_time? i believe not
        # because since we are skipping time, only relative times is what ends up mattering
        # but what about the end time? it is now outdated, we should be giving it the amount of time we skipped
        # we can rely on end_time-start_time for this, should this be a fence post number? dont believe so
        return max(range(n), key=lambda x: result[x])
