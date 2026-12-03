import numpy as np

def qr_decomposition(A: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    """
    Perform QR decomposition using Gram-Schmidt process.
    
    Args:
        A: An m x n matrix represented as list of lists
    
    Returns:
        Tuple of (Q, R) where Q is orthogonal and R is upper triangular
    """
    # Your code here
    A = np.array(A, dtype=float)
    m, n = A.shape

    Q = []
    R = np.zeros((n,n))

    for i in range(n):
        a_i = A[:,i]
        u = a_i.copy()

        for j,q in enumerate(Q):
            R[j, i] = np.dot(q, a_i)
            u = u - R[j, i] * q 

        R[i, i] = np.linalg.norm(u)

        q_i = u / R[i, i]

        Q.append(q_i)
    Q = np.column_stack(Q)

    return Q, R