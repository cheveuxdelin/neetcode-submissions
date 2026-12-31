class Solution:
    def visibleMountains(self, peaks: List[List[int]]) -> int:
        # easy. i remember this one. a peak is covered is both of its ends are covered or overlapping 
        # how do we check that?
        # shouldnt be as hard as we think. we just meed to keep track of each time the finishing point of a mountain
        # is reset
        # that means that a mountain is uncovered

        mountain_points = [(x-y, x+y) for x, y in peaks]
        counter = collections.Counter(mountain_points)
        # sorting like this is strictly necessary to find the solution
        mountain_points.sort(key=lambda x: (x[0], -x[1]))

        last_end = -sys.maxsize
        result = 0

        for starting_point, ending_point in mountain_points:
            if ending_point > last_end:
                last_end = ending_point
                if counter[(starting_point, ending_point)] == 1:
                    result += 1
        return result