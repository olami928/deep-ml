import numpy as np

def lu_decomposition(A: list) -> tuple:
    """
    Perform LU decomposition on a square matrix using Doolittle's method.
    
    Args:
        A: Square matrix as a list of lists
    
    Returns:
        tuple: (L, U) where L is lower triangular with 1s on diagonal,
               U is upper triangular, and A = L @ U
    """    

    A = np.array(A, dtype=float)
    n = A.shape[0]
    L = np.eye(n)
    U = np.zeros((n, n))

    for i in range(n):
        for j in range(i, n):
            total = 0
            for k in range(i):
                total += L[i, k] * U[k, j]
            U[i, j] = A[i, j] - total
        for j in range(i + 1, n):
            total = 0
            for k in range(i):
                total += L[j, k] * U[k, i]
            L[j, i] = (A[j, i] - total) / U[i, i]
    
    return (L, U)