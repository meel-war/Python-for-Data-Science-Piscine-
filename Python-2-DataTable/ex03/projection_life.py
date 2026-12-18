from load_csv import load
import matplotlib.pyplot as plt


def projection_life(income_path: str, life_path: str):
    """Compare GDP per capita and life expectancy for each country in 1900
      using a scatter plot."""
    income = load(income_path)
    life = load(life_path)

    if (income is None or life is None):
        return
    try:
        income = income.set_index("country")
        life = life.set_index("country")
        income = income["1900"]
        life = life["1900"]
        income = income.replace({"k": "e3"}, regex=True).astype(float)
        life = life.astype(float)
        income, life = income.align(life, join="inner")
        plt.scatter(income, life, label="Countries")
        plt.xscale("log")
        plt.ylabel("Life Expectancy")
        plt.xlabel("Gross domestic product")
        plt.xticks([300, 1_000, 10_000], ["300", "1K", "10K"])
        plt.title("1900")
        plt.legend(loc='lower right')
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run the GDP and life expectancy visualization."""
    income = "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    life = "life_expectancy_years.csv"
    projection_life(income, life)


if __name__ == "__main__":
    main()