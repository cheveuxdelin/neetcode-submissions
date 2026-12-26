import bisect

class Solution:
    def kEmptySlots(self, bulbs: List[int], k: int) -> int:
        turned_on = []

        for i, bulb in enumerate(bulbs):
            position = bisect.bisect_left(turned_on, bulb)
            turned_on.insert(position, bulb)
            for neighbor in [position-1, position+1]:
                if 0 <= neighbor < len(turned_on) and abs(turned_on[position] - turned_on[neighbor])  == k+1:
                    return i+1
        return -1
            