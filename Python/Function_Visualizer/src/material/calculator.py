import numpy as np
from sympy import symbols, lambdify, sympify

__variable = symbols("x")

def calculate_data_points(f: str, min_: int, max_: int, step_width: float = 0.1) -> np.ndarray:
    """
    Calculate the data points for a function f
    
    Parameters
    ----------
    f : str
        Function (with "x" as variable)
    min_ : int
        Lower bound for visualization
    max_ : int
        Upper bound for visualization
    step_width : float = 0.1
        Step width (The lower, the smoother - The higher, the edge'ier)
    
    Return
    ------
    np.ndarray :
        y-axis data points
    """
    res = np.array([])
    f = lambdify(__variable, sympify(f))
    for i in np.arange(min_, max_ + step_width, step_width):
        res = np.append(res, f(i))
    return res