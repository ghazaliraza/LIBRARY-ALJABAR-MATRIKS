def kali(A, B):
    return [
        [sum(A[j][k] * B[k][i] for k in range(3)) for i in range(3)]
        for j in range(3)
    ]


def jumlah(A, B):
    return [
        [A[i][j] + B[i][j] for j in range(3)]
        for i in range(3)
    ]


def transpose(A):
    return [
        [A[j][i] for j in range(3)]
        for i in range(3)
    ]