class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # [0, 1]
        # [1, 0] 
        # frow = 1/0

        frow = -1
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    if i == 0:
                        frow = 0
                    else:
                        matrix[i][0] = 0

                    matrix[0][j] = 0
        
        for i in range(1, len(matrix)):
            if matrix[i][0] == 0:
                for j in range(1, len(matrix[0])):
                    matrix[i][j] = 0
        for j in range(len(matrix[0])):
            if matrix[0][j] == 0:
                for i in range(1, len(matrix)):
                    matrix[i][j] = 0
        if frow == 0:
            for j in range(len(matrix[0])):
                matrix[0][j] = 0
