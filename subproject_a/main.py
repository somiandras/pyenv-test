import polars as pl

pl.DataFrame([1, 2, 3]).write_csv("output.csv")
