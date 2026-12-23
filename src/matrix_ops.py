class MatrixOps:

    def multiply(self,A,B):
        if len(A)==0 or len(A[0])==0 or len(B)==0 or len(B[0])==0:
            raise ValueError("Matrices cannot be empty")

        if len(A[0]) != len(B):
            raise ValueError("Incompatble Matrices")

        
        M = len(A)
        N = len(A[0]) # len(B)
        P = len(B[0])

        result = [[0 for _ in range(P)] for _ in range(M)]

        for i in range(M):
            for k in range(N):
                if A[i][k] ==0:
                    continue
                for j in range(P):
                    result[i][j] += A[i][k] * B[k][j]

        return result


A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

C = [[1, 0, 0],
     [-1, 0, 3]]

D = [[7, 0, 0],
     [0, 0, 0],
     [0, 0, 1]]

m = MatrixOps()
print(m.multiply(A,B))

print(m.multiply(C,D))
