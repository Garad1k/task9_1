import pandas as pd
import matplotlib.pyplot as plt


def plot_books_2023(df: pd.DataFrame, ax: plt.Axes) -> None:
    #Линейный график
    data_2023 = df[df["year"] == 2023].sort_values("month")

    ax.plot(
        data_2023["month"],
        data_2023["books_read"],
        marker="o",
        color="red",
        label="Прочитано книг/страниц",
    )

    ax.set_title("Прочитанные книги/страницы 2023")
    ax.set_xlabel("Месяцы")
    ax.set_ylabel("Количество книг/страниц")
    ax.grid(True)
    ax.legend()


def plot_pages_2024(df: pd.DataFrame, ax: plt.Axes) -> None:
    #Столбчатая диаграмма
    data_2024 = df[df["year"] == 2024].sort_values("month")

    ax.bar(
        data_2024["month"],
        data_2024["pages_read"],
        color="green",
        label="Прочитано книг/страниц",
    )

    ax.set_title("Прочитанные книги/страницы 2024")
    ax.set_xlabel("Месяцы")
    ax.set_ylabel("Количество книг/страниц")
    ax.grid(True)
    ax.legend()


def main() -> None:
    df = pd.read_csv("books.csv")
    df = df.rename(columns={
        "Год": "year",
        "Месяц": "month",
        "Книги": "books_read",
        "Страницы": "pages_read",
    })
    # Два графика на одном холсте
    fig = plt.figure(figsize=(12, 5))
    ax1 = plt.subplot(1, 2, 1)
    ax2 = plt.subplot(1, 2, 2)

    plot_books_2023(df, ax1)
    plot_pages_2024(df, ax2)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
