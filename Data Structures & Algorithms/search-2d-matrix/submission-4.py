class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) * len(matrix[0])

        while left < right:
            mid = (left + right) // 2
            div, mod = divmod(mid, len(matrix[0]))

            if matrix[div][mod] >= target:
                right = mid
            else:
                left = mid + 1

        div, mod = divmod(left, len(matrix[0]))
        return left < len(matrix) * len(matrix[0]) and matrix[div][mod] == target