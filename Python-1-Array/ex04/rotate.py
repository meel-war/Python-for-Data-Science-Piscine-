import matplotlib.pyplot as plt
from load_image import ft_load
from PIL import Image
import numpy as np


def ft_rotate(path: str):
    """Load, crop and convert an image to grayscale
    transpose it manually and display the result."""
    try:
        img = ft_load(path)
        if img is None:
            raise ValueError("image could not be loaded")
        img = img[100:500, 450:850]
        img = np.array(Image.fromarray(img).convert("L"))
        img = img[:, :, np.newaxis]
        row, column = img.shape
        print(img)
        rotated_img = np.empty((column, row), dtype=img.dtype)
        for j in range(column):
            for i in range(row):
                rotated_img[j, i] = img[i, j]
        print(f"New shape after Transpose: {rotated_img.shape}")
        print(rotated_img)
        plt.imshow(rotated_img, cmap="gray")
        plt.show()
        return
    except (ValueError, TypeError, OSError) as e:
        print(f"error: {e}")
        return


def main():
    """Run the image transpose demonstration."""
    ft_rotate("animal.jpeg")


if __name__ == "__main__":
    main()
