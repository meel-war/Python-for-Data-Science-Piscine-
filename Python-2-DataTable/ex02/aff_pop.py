from load_csv import load
import matplotlib.pyplot as plt


def aff_pop(path: str):
    """Display the life expectancy of France."""
    graph = load(path)
    if graph is None:
        return
    try:
        graph = graph.set_index("country")
        graph = graph.replace(
            {"k": "e3", "M": "e6", "B": "e9"},
            regex=True
        ).astype(float)
        graph = graph.loc[:, "1800":"2050"]
        years = graph.columns.astype(int)
        plt.plot(years, graph.loc["France"], label="France")
        plt.plot(years, graph.loc["Belgium"], label="Belgium")
        plt.yticks([20_000_000, 40_000_000, 60_000_000], ["20M", "40M", "60M"])
        plt.ylim(0, 80_000_000)
        plt.xlim(1800, 2050)
        plt.ylabel("Population")
        plt.xlabel("Year")
        plt.title("Population Projections")
        plt.legend(loc='lower right')
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run the program and try different path."""
    aff_pop("population_total.csv")


if __name__ == "__main__":
    main()