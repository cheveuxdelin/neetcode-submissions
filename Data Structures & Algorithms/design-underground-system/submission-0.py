import collections
class UndergroundSystem:
    def __init__(self):
        self.checkins = {}
        self.completed = collections.defaultdict(lambda: [0, 0])

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.checkins[id] = (stationName, t)
        
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_time = self.checkins.pop(id)

        self.completed[(start_station, stationName)][0] += 1
        self.completed[(start_station, stationName)][1] += t-start_time # end time is already fence posted
        
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        if (startStation, endStation) not in self.completed:
            return 0

        arr = self.completed[(startStation, endStation)]
        return arr[1]/arr[0]

