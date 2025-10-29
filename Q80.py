A=[[1,2,3],[4,5,6],[7,8,9]]
B=[[9,8,7],[6,5,4],[3,2,1]]
def add(X,Y): return [[X[i][j]+Y[i][j] for j in range(3)] for i in range(3)]
def sub(X,Y): return [[X[i][j]-Y[i][j] for j in range(3)] for i in range(3)]
def mul(X,Y):
    R=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            for k in range(3): R[i][j]+=X[i][k]*Y[k][j]
    return R
def trans(X): return [[X[j][i] for j in range(3)] for i in range(3)]
print(add(A,B)); print(sub(A,B)); print(mul(A,B)); print(trans(A))
