import bisect

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        # treat the matrix as one sorted list of length m*n; position k lives at row k // n, column k % n
        i = bisect.bisect_left(range(m * n), target, key=lambda k: matrix[k // n][k % n])
        return i < m * n and matrix[i // n][i % n] == target