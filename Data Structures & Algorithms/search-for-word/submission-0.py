class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool: 
        row,col = len(board), len(board[0])
        def backtrack(r,c,i):
            if board[r][c] != word[i]:
                return False
            if i ==len(word)-1:
                return True

            temp , board[r][c] = board[r][c], '#'
            ok = any(0<=nr<row and 0<=nc<col and backtrack(nr,nc,i+1) for nr,nc in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)))
            board[r][c] = temp
            return ok


        return any(backtrack(r,c,0) for r in range(row) for c in range(col))