import numpy as np

def check_positive_definite(matrix: list) -> dict:
    """
    Check if a matrix is positive definite and compute its eigenvalues.
    
    Args:
        matrix: A 2D list representing a square matrix
        
    Returns:
        dict with 'is_positive_definite' (bool) and 'eigenvalues' (list of floats sorted ascending)
    """
    # Your code here
    A = np.array(matrix, dtype=float)
    m, n = A.shape

    is_symmetric = np.allclose(A, A.T)

    result = {}

    if m != n:
        raise ValueError('Matrix must be a square matrix')

    det = np.linalg.det(A)
    

    eigenvalues = np.linalg.eigvals(A)
    result['eigenvalues'] = np.round(sorted(eigenvalues.real.tolist()),4).tolist()

    is_positive = is_symmetric and np.all(eigenvalues > 0)

    result['is_positive_definite'] = bool(is_positive)

    return result