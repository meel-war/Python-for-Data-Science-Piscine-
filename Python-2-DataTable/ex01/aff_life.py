from load_csv import load
import matplotlib.pyplot as plt


def aff_life(path: str):
    """Display the life expectancy of France."""
    graph = load(path)
    if graph is None:
        return
    try:
        france = graph[graph["country"] == "France"]
        years = france.columns[1:]
        life = france.iloc[0, 1:]
        plt.plot(years, life)
        plt.ylabel("Life expectancy")
        plt.xlabel("Year")
        plt.title("France Life expectancy Projections")
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run the program and try different path."""
    aff_life("life_expectancy_years.csv")


if __name__ == "__main__":
    main()