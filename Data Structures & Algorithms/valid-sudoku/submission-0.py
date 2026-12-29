from itertools import product

class Solution:

    def isValidRow(self, row: List[str] | tuple[str, ...]) -> bool:
        seen: set[str] = set()
        for char in row:
            if char == '.':
                continue
            if char in seen:
                return False
            seen.add(char)
        return True
        
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for row in board:
            if not self.isValidRow(row):
                return False
        for col in zip(*board):
            if not self.isValidRow(col):
                return False
        
        for i,j in product(range(0,9,3), repeat=2):
            box = [board[r][c] for r in range(i,i+3) for c in range(j, j+3)]
            if not self.isValidRow(box):
                return False
            
        return True