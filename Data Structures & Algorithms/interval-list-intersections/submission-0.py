class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        # its finding conflicts between two meeting room schedules
        # honestly im finding hard to find the right approach on this, its not obvious

        # we can have two pointers
        # when there are no match, we advance both
        # when there is a match of intersections, we calculate the intersection AND advance the sorter interval

        # honestly since they seem to not be sorted already, if we are going to sort anyways, why dont we just condense them to a single array and just find the intersections just like that

        # LETS BREAK THE PROBLEM DOWN
        # with two functions
        # one to say if they intersect, the other to calculate the intersection

        def are_intersecting(a, b):
            return max(a[0], b[0]) <= min(a[1], b[1])
        def calculate_intersection(a, b):
            return [max(a[0], b[0]), min(a[1], b[1])]
        
        i = 0
        j = 0
        result = []

        while i < len(firstList) and j < len(secondList):
            if are_intersecting(firstList[i], secondList[j]):
                result.append(calculate_intersection(firstList[i], secondList[j]))
            # we advance the one that ends earliest
            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1
        return result
        