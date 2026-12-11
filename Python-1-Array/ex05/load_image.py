from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """Load an image, convert it to RGB and
      return its pixels as a NumPy array."""
    try:
        if not isinstance(path, str) or not path:
            raise TypeError("argument must be a valid path")
        with Image.open(path) as img:
            imgArr = np.array(img.convert("RGB"))
            print(f"The shape of image is: {imgArr.shape}")
            return imgArr
    except (TypeError, OSError, ValueError) as e:
        print(f"Error: {e}")
        return None


def main():
    """Test the image loading function."""
    print(ft_load("landscape.jpg"))


if __name__ == "__main__":
    main()
