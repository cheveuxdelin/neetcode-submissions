class Solution:
    def kEmptySlots(self, bulbs: List[int], k: int) -> int:
        # i believe that a brute force solution could just be
        # keep array of currently turned on, on each change of light,
        # just check if theres the condition
        # i dont see why not since its random access.
        # its gonna be square yeah but whatever

        lights = [False] * len(bulbs)

        for day, bulb in enumerate(bulbs):
            light_turning_on = bulb-1
            lights[light_turning_on] = True

            for candidate in [light_turning_on-k-1, light_turning_on+k+1]:
                if 0 <= candidate < len(lights) and lights[candidate]:
                    for i in range(min(candidate, light_turning_on)+1, max(candidate, light_turning_on)):
                        if lights[i]:
                            break
                    else:
                        return day+1
        return -1