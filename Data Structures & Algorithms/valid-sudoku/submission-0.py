class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            row=[]
            for j in range(9):
                if board[i][j]!='.':
                    row.append(board[i][j])
            if len(row)!=len(set(row)):
                return False
        for j in range(9):
            col=[]
            for i in range(9):
                if board[i][j]!='.':
                    col.append(board[i][j])
            if len(col)!=len(set(col)):
                    return False
        for r in range(0,9,3):
            for c in range(0,9,3):
                box=[]
                for i in range(r,r+3):
                    for j in range(c,c+3):
                        if board[i][j]!='.':
                            box.append(board[i][j])
                if len(box)!=len(set(box)):
                    return False
        return True