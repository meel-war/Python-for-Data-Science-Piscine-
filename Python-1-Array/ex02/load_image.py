from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    try:
        if not isinstance(path, str) or not path:
            raise TypeError("argument must be a valid path")
        with Image.open(path) as img:
            imgArr = np.array(img.convert("RGB"))
            print(f"The shape of image is: {imgArr.shape}")
            print(imgArr)
            return imgArr
    except (TypeError, OSError, ValueError) as e:
        print(f"Error: {e}")
        return None


def main():
    print(ft_load("landscape.jpg"))


if __name__ == "__main__":
    main()
