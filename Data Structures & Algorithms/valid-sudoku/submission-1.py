from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_seen = defaultdict(set) # row : vals
        col_seen = defaultdict(set) # col : vals
        box_seen = defaultdict(set) # box coordinates : vals
        rows = len(board)
        cols = len(board[0])
        for r in range(rows):
            for c in range(cols):
                if board[r][c] != ".":
                    if board[r][c] in col_seen[c]:
                        return False
                    else:
                        col_seen[c].add(board[r][c])
                    if board[r][c] in row_seen[r]:
                        return False
                    else:
                        row_seen[r].add(board[r][c])
                    box = (r//3,c//3)
                    if board[r][c] in box_seen[box]:
                        return False
                    else:
                        box_seen[box].add(board[r][c])
        return True