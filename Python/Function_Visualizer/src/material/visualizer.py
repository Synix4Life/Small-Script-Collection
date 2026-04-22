import matplotlib.pyplot as plt
import numpy as np

def visualize(y_points : np.ndarray, min_: int, max_: int, step_width: float = 0.1, linear: bool = True, fix: bool = True) -> None:
    """
    Method to visualize the function of your desire using matplotlib
    
    Parameters
    ----------
    y_points : np.ndarray
        The y-axis data points
    min_ : int
        Lower bound for visualization
    max_ : int
        Upper bound for visualization
    step_width : float = 0.1
        Step width (The lower, the smoother - The higher, the edge'ier)
    linear: bool = True
        Linear y-axis for visualization
    fix: bool = True
        Fix the plot to the [0,0]-point
    """
    x_points = np.array([])
    for i in np.arange(min_, max_ + step_width, step_width):
        x_points = np.append(x_points, i)
    plt.plot(x_points, y_points, linestyle='solid', color='red')
    if linear:
        plt.xscale('linear')
        plt.yscale('linear')
    if fix:
        ax = plt.gca()
        ax.spines['left'].set_position(('data', 0))
        ax.spines['bottom'].set_position(('data', 0))
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
    plt.show()
