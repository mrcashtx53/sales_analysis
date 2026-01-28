import pandas as pd


def load_example():
    return pd.DataFrame({"product": ["a", "b", "a"], "sales": [10, 5, 7]})


def total_by_product(df):
    return df.groupby("product", as_index=False)["sales"].sum()


if __name__ == "__main__":
    df = load_example()
    print(total_by_product(df))
