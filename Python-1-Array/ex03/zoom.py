import matplotlib.pyplot as plt
from load_image import ft_load
from PIL import Image
import numpy as np


def ft_zoom(path: str):
    """Load an image, crop a 400x400 area, convert it to grayscale,
    and display the resulting pixels and image."""
    try:
        img = ft_load(path)
        if img is None:
            raise ValueError("image could not be loaded")
        print(img)
        img = img[100:500, 450:850]
        img = np.array(Image.fromarray(img).convert("L"))
        img = img[:, :, np.newaxis]
        print(f"New shape after slicing: {img.shape}")
        print(img)
        plt.imshow(img, cmap="gray")
        plt.show()
        return
    except (ValueError, TypeError, OSError) as e:
        print(f"error: {e}")
        return


def main():
    """Run the image zoom demonstration."""
    ft_zoom("animal.jpeg")


if __name__ == "__main__":
    main()
