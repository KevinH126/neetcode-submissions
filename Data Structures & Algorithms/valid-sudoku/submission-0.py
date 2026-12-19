class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        secs = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[0])):
                num = board[i][j]
                if num == ".":
                    continue
                
                sec = (i//3, j//3)
                if i in rows and num in rows[i]:
                    return False
                if j in cols and num in cols[j]:
                    return False
                if sec in secs and num in secs[sec]:
                    return False
                
                rows[i].add(num)
                cols[j].add(num)
                secs[sec].add(num)
        return True 