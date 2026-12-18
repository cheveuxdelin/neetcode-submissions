class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        events = []

        for n_passengers, from_t, to_t in trips:
            events.append((from_t, n_passengers))
            events.append((to_t, -n_passengers))
        events.sort()

        current_passengers = 0

        for _, delta in events:
            current_passengers += delta
            if current_passengers > capacity:
                return False
        return True