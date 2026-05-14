You are given a M*N matrix.
Of mostly 0's but at most one component of square of 1's.
Side of the square will be at least sqrt N
0 0 0
0 1 1
0 1 1
Divyam Bhutani
3:42 PM
Print the indices of first and last element of square of 1's.
output - (1,1) (2,2)

def matrix(mat):
    row=len(mat)
    col=len(mat[0])

    s=none
    e=none

    for i in range(row):
        for j in range(col):
            if mat[i][j]==1:
                if s in none:
                    s=(i,j)
                e=(i,j)


