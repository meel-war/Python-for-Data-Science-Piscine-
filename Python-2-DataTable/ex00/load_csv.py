import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a CSV dataset, print its dimensions and return a DataFrame.
    Return None if loading fails."""
    try:
        if not isinstance(path, str) or not path:
            raise TypeError("Invalid path")
        file = pd.read_csv(path)
        print(f"Loading dataset of dimensions {file.shape}")
        return file
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    """Test the CSV dataset loading function."""
    print(load("life_expectancy_years.csv"))


if __name__ == "__main__":
    main()