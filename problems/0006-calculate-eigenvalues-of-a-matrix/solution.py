def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:

    a = matrix[0][0]
    b = matrix[0][1]
    c = matrix[1][0]
    d = matrix[1][1]
    
    trace = a + d

    import math

    determinant  = (a * d) - (b * c)

    descriminant = trace**2 - (4 * determinant)

    eigenvalue1 = (trace + math.sqrt(descriminant)) / 2

    eigenvalue2 = (trace - math.sqrt(descriminant)) / 2

    return sorted([eigenvalue1, eigenvalue2], reverse=True)