import numpy as np
import cv2
from pathlib import Path

def binary_to_ascii(_binary_array: np.ndarray) -> str:
    """
    Convert a binary array into its ASCII representation

    Parameters
    ----------
    _binary_array : np.ndarray
        Binary array, can be 2D
    
    Returns
    -------
    str
        ASCII string
    """
    binary_string = ''.join(map(str, _binary_array.flatten()))

    length = len(binary_string)
    trimmed_length = length - (length % 8)
    binary_string = binary_string[:trimmed_length]

    ascii_chars = [chr(int(binary_string[i:i+8], 2)) for i in range(0, len(binary_string), 8)]

    return ''.join(ascii_chars)

def image_to_array(filename: str) -> np.array:
    """
    Read a black-white pixel *.png image file

    Parameters
    ----------
    filename : str
        Filename of the file to get the data from
    
    Returns
    -------
    np.array
        The pixelated data as an array
    """
    if not Path(filename).is_file():
        raise FileNotFoundError(f"Image file not found: '{filename}'")

    img = cv2.imread(filename, cv2.IMREAD_GRAYSCALE)
    return (img < 128).astype(int)

def reconstruct(filename: str) -> str:
    """
    Decode / Reconstruct a black-white pixel *.png image data file

    Parameters
    ----------
    filename : str
        Filename of the file to get the data from
    
    Returns
    -------
    str
        Reconstructed ASCII string from the image
    """
    result = image_to_array(filename)
    return binary_to_ascii(result)
