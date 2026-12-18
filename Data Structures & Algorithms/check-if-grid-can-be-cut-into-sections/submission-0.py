class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        def helper(points):
            sorted_points = sorted(points)

            def are_intersecting(a, b):
                return max(a[0], b[0]) < min(a[1], b[1])
            def get_merged(a, b):
                return [min(a[0], b[0]), max(a[1], b[1])]
            
            merged_intervals = [sorted_points[0]]

            for i in range(1, len(sorted_points)):
                if are_intersecting(merged_intervals[-1], sorted_points[i]):
                    merged_intervals[-1] = get_merged(merged_intervals[-1], sorted_points[i])
                else:
                    merged_intervals.append(sorted_points[i])
            
            return len(merged_intervals) > 2

        
        horizontals = [[r[0], r[2]] for r in rectangles]
        verticals = [[r[1], r[3]] for r in rectangles]
    
        return helper(horizontals) or helper(verticals)