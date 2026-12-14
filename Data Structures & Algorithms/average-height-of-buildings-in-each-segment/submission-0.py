# is the average noise? as a value in itself?
# meaning do we only have to care whether a new building arrived, and not whether the averages are the same
# no. because if they are the same height, they are the same.
# i think it only changes if they are NOT the same height
# but its rounded down tho, so we do gotta care about averages
class Solution:
    def averageHeightOfBuildings(self, buildings: List[List[int]]) -> List[List[int]]:
        events = []

        for start, end, height in buildings:
            events.append((start, 1, height))
            events.append((end, -1, height))
        events.sort()
        
        result = []

        current_average = None
        current_start = None

        n_buildings = 0
        current_total_height = 0

        for i, (position, delta, height) in enumerate(events):
            n_buildings += delta
            current_total_height += height * delta
            average = current_total_height // n_buildings if n_buildings else None

            # more events at this same position? apply them before reading the state
            if i + 1 < len(events) and events[i + 1][0] == position:
                continue

            if current_start is None:
                current_start = position
                current_average = average
            else:
                # if not same average height, we update and record to result
                if current_average != average:
                    result.append([current_start, position, current_average])

                    if n_buildings > 0:
                        current_start = position
                        current_average = average
                    else:
                        current_average = None
                        current_start = None
                # else, we just keep going
        return result











