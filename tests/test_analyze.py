from src import analyze
import pandas as pd


def test_total_by_product():
    df = pd.DataFrame({"product": ["x", "x", "y"], "sales": [1, 2, 3]})
    out = analyze.total_by_product(df)
    assert out.loc[out.product == "x", "sales"].values[0] == 3
