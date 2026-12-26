def poly_term_derivative(c: float, x: float, n: float) -> float:
    # Your code here
    return 0 if n == 0 else x**(n - 1) * c*n