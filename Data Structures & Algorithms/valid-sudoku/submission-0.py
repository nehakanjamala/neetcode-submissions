from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_seen = defaultdict(set) # row index : number
        col_seen = defaultdict(set) # column index : number
        box_seen = defaultdict(set) # box : number
        # loop one by one thru the 2d grid (nested loop)
        # if it's already in seen, false
        # if it's not in seen we add it
        rows = len(board)
        cols = len(board[0])

        for r in range(rows):
            for c in range(cols):
                # check if it's already in a column
                if board[r][c] != ".":
                    if board[r][c] in col_seen[c]:
                        return False
                    else:
                        col_seen[c].add(board[r][c])
                    # check if it's already in a box
                    box = (r//3, c//3)
                    if board[r][c] in box_seen[box]:
                        return False
                    else:
                        box_seen[box].add(board[r][c])
                    # check if it's already in a row
                        if board[r][c] in row_seen[r]:
                            return False
                        else:
                            row_seen[r].add(board[r][c])
        return True
            
