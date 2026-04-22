from material import calculate_data_points, visualize
import numpy as np

def vis_f(f: str, min_: int, max_: int, step: float = 0.1, linear: bool = True, fix: bool = True) -> None:
    """
    Method to visualize the function of your desire. Takes function and bounds into it, calculates the data points and visualizes it using matplotlib
    
    Parameters
    ----------
    f : str
        Function (with "x" as variable)
    min_ : int
        Lower bound for visualization
    max_ : int
        Upper bound for visualization
    step : float = 0.1
        Step width (The lower, the smoother - The higher, the edge'ier)
    linear: bool = True
        Linear y-axis for visualization
    fix: bool = True
        Fix the plot to the [0,0]-point
    """
    res: np.ndarray = calculate_data_points(f, min_, max_, step)
    visualize(res, min_, max_, step, linear, fix)
