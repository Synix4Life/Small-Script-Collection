import numpy as np
import cv2

def ascii_to_binary(_text: str) -> np.ndarray:
    """
    Convert an ASCII string into a formatted binary string

    Parameters
    ----------
    _text : str
        ASCII encoded string
    
    Returns
    -------
    np.ndarray
        A formatted np.array (formatted to be a padded quadratic 2D- array)

    """
    binary_string = ''.join([bin(ord(char))[2:].zfill(8) for char in _text])
    num_bits = len(binary_string)

    height = int(np.floor(np.sqrt(num_bits)))
    width = int(np.ceil(num_bits / height))

    padded_binary_string = binary_string.ljust(height * width, '0')

    return np.array(list(padded_binary_string), dtype=int).reshape((height, width))

def array_to_image(_array: np.array, filename: str):
    """
    Encode a binary array into a black-white pixel image

    Parameters
    ----------
    _array : np.array
        Data as binary (may be formatted)
    filename : str
        Filename for the file the data shall be written to. Must be a *.png file
    """
    img = (1 - _array) * 255
    cv2.imwrite(filename, img.astype(np.uint8))

def generate(message: str, filename: str) -> None:
    """
    Generate the image-encoded message

    Parameters
    ----------
    message : str
        ASCII encoded message string 
    filename : str
        Filename for the file the data shall be written to. Must be a *.png file
    """    
    binary = ascii_to_binary(message)
    array_to_image(binary, filename)
