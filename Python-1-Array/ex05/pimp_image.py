import matplotlib.pyplot as plt
from load_image import ft_load
import numpy as np


def ft_check_array(array):
    """Check the validity of the image passed to
    the others functions"""
    if not isinstance(array, np.ndarray):
        raise TypeError("Argument must be a NumPy array!")

    if array.ndim != 3 or array.shape[2] != 3:
        raise ValueError("Array must be a 3D RGB image!")

    if array.size == 0:
        raise ValueError("Array cannot be empty!")

    if array.dtype != np.uint8:
        raise TypeError("Array must contain uint8 pixels!")


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Inverts the color of the image received."""
    new_Array = array.copy()
    for row in new_Array:
        for pixel in row:
            pixel[0] = 255 - pixel[0]
            pixel[1] = 255 - pixel[1]
            pixel[2] = 255 - pixel[2]
    plt.imshow(new_Array)
    plt.show()
    return (new_Array)


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keep only the red channel of the image."""
    new_Array = array.copy()
    for row in new_Array:
        for pixel in row:
            pixel[1] = 0
            pixel[2] = 0
    plt.imshow(new_Array)
    plt.show()
    return (new_Array)


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keep only the green channel of the image."""
    new_Array = array.copy()
    for row in new_Array:
        for pixel in row:
            pixel[0] = 0
            pixel[2] = 0
    plt.imshow(new_Array)
    plt.show()
    return (new_Array)


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keep only the blue channel of the image."""
    new_Array = array.copy()
    for row in new_Array:
        for pixel in row:
            pixel[0] = 0
            pixel[1] = 0
    plt.imshow(new_Array)
    plt.show()
    return (new_Array)


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Convert the image to grayscale."""
    new_Array = array.copy()
    for row in new_Array:
        for pixel in row:
            pixel[0] = pixel[1]
            pixel[2] = pixel[1]
    plt.imshow(new_Array)
    plt.show()
    return (new_Array)


def main():
    try:
        array = ft_load("landscape.jpg")
        ft_check_array(array)
        if (array is None):
            raise ValueError("The array is none")
        print(array)
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
        print(ft_invert.__doc__)
    except ValueError as e:
        print(f"error: {e}")
        return


if __name__ == "__main__":
    main()
