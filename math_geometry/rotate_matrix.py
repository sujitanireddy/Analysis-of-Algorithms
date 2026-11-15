#Question -> https://neetcode.io/problems/rotate-matrix/question?list=neetcode150

"""         
            i
            L           R
            0   1   2   3
    T   0   1   2   3   4
        1   5   6   7   8
        2   9   10  11  12
    B   3   13  14  15  16

(0,0) -> (0,3) -> (3,3) -> (3,0) -> (0,0)

(0,1) -> (1,3) -> (3,2) -> (2,0) -> (0,1)

(0,2) -> (2,3) -> (3,1) -> (1,0) -> (0.2)

"""
#Function to rotate a matrix clockwise once
def rotate_matrix(matrix: list[list[int]]) -> list[list[int]]:
    
    top, bottom = 0, len(matrix) - 1

    while top < bottom:

        for i in range(bottom - top):

            left, right = top, bottom

            top_left = matrix[top][left + i]

            matrix[top][left + i] = matrix[bottom - i][left]

            matrix[bottom - i][left] = matrix[bottom][right - i]

            matrix[bottom][right - i] = matrix[top + i][right]

            matrix[top + i][right] = top_left
        
        top += 1
        bottom -= 1
    










