class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [
            (0,1),
            (0,-1),
            (1, 0),
            (-1, 0)
        ]
        visited = [[False] * len(board[0]) for _ in range(len(board))]

        def in_bounds(i: int, j: int) -> bool:
            return 0 <= i < len(board) and 0 <= j < len(board[0])

        def helper(word_index: int, i: int, j: int):
            if word_index == len(word):
                return True
            if not in_bounds(i, j) or board[i][j] != word[word_index] or visited[i][j]:
                return False
            
            visited[i][j] = True

            for di, dj in directions:
                ii = i+di
                jj = j+dj
                if helper(word_index+1, ii, jj):
                    return True
            
            visited[i][j] = False
            return False
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if helper(0, i, j):
                    return True
        return False
        
