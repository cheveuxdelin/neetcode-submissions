class HeapElement:
    def __init__(self, available_at: int, processing_time: int, index: int) -> None:
        self.available_at = available_at
        self.processing_time = processing_time
        self.index = index
    
    def __lt__(self, other):
        if self.processing_time == other.processing_time:
            return self.index < other.index
        return self.processing_time < other.processing_time

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # available tasks need [smallest_processing_time, smallest_index, ]
        backlog = [HeapElement(available_at, processing_time, i) for i, (available_at, processing_time) in enumerate(tasks)]
        backlog.sort(key=lambda x: x.available_at, reverse=True)
        available_tasks = []
        t = 0
        result = []

        while len(result) < len(tasks):
            if not available_tasks:
                t = backlog[-1].available_at
                while backlog and backlog[-1].available_at == t:
                    heapq.heappush(available_tasks, backlog.pop())
            
            current_task = heapq.heappop(available_tasks)
            result.append(current_task.index)
            # we process it (we update the t) (this is where i had some friction of thought)
            t += current_task.processing_time

            while backlog and backlog[-1].available_at <= t:
                heapq.heappush(available_tasks, backlog.pop())
        return result
            


