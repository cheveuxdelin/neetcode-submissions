class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        def convert(x: str) -> int:
            hours, minutes = x.split(":")
            return int(hours) * 60 + int(minutes)
        
        times = [convert(time) for time in timePoints]
        # we sort to compare linearly
        times.sort()
        # we check until the second to last
        min_distance = sys.maxsize
        for i in range(len(times)-1):
            print(times[i], times[i+1])
            min_distance = min(min_distance, times[i+1]-times[i])

        midnight = 24*60

        return min(min_distance, midnight-times[-1]+times[0])

# this wouldnt work
# def convert(x: str) -> int:
#     hours, minutes = x.split(":")
#     return int(hours) * 60 + int(minutes)

# times = [convert(time) for time in timePoints]
# # we sort to compare linearly
# times.sort()
# # we repeat the first element at the end to check the circularity
# times.append(times[0])
# # we check until the second to last
# min_distance = sys.maxsize
# for i in range(len(times)-1):
#     print(times[i], times[i+1])
#     min_distance = min(min_distance, abs(times[i]-times[i+1]))
# return min_distance
# i believe the easier way is to just actually compare each difference normally
# and separately, compare that minimum, to distance_of_last_to_midnight+distance_of_first_to_midnight