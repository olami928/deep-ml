from typing import Callable
import numpy as np

def compute_hessian(f: Callable[[list[float]], float], point: list[float], h: float = 1e-5) -> list[list[float]]:
    """
    Compute the Hessian matrix of function f at the given point using finite differences.
    
    Args:
        f: A scalar function that takes a list of floats and returns a float
        point: The point at which to compute the Hessian (list of coordinates)
        h: Step size for finite differences (default: 1e-5)
        
    Returns:
        The Hessian matrix as a list of lists (n x n where n = len(point))
    """
    # Your code here
    p = np.array(point, dtype=float)
    n = len(p)

    H = np.zeros((n,n))

    for i in range(n):
        ei = np.zeros(n)
        ei[i] = 1

        for j in range(n):
            ej = np.zeros(n)
            ej[j] = 1

            p1 = p + h * ei + h * ej
            p2 = p + h * ei - h * ej
            p3 = p - h * ei + h * ej
            p4 = p - h * ei - h * ej

            f1 = f(p1.tolist())
            f2 = f(p2.tolist())
            f3 = f(p3.tolist())
            f4 = f(p4.tolist())

            H[i, j] = (f1 - f2 - f3 + f4) / (4 * h**2)

    return H.tolist()