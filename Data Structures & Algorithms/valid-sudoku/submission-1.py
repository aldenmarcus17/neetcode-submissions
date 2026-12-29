class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, columns, squares = [0] * 9, [0] * 9, [0] * 9

        for row in range(9):
            for col in range(9):
                curr = board[row][col]

                if curr != ".":
                    val = int(curr) - 1
                    mask = 1 << val

                    if rows[row] & mask or columns[col] & mask or squares[(row//3)*3 + (col//3)] & mask:
                        return False
                    
                    rows[row] |= mask
                    columns[col] |= mask
                    squares[(row//3)*3 + (col//3)] |= mask
        
        return True
                



