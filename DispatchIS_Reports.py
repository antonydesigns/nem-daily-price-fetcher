import pandas as pd
import csv


def get_maximum_column_count(file) -> int:
    row_lengths = []
    with open(file, newline="") as f:
        for row in csv.reader(f):
            row_lengths.append(len(row))
    return max(row_lengths)


def read_csv(file, max_columns) -> pd.DataFrame:
    return pd.read_csv(
        file, header=None, names=range(max_columns), dtype=str, usecols=range(70)
    )


def label_table_splits(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = df.columns.astype(str)
    df["table_num"] = (df["0"] == "I").cumsum()
    return df


def filter_table_by_name(df: pd.DataFrame, name) -> pd.DataFrame:
    df = df.copy()
    return df[df["2"] == name].copy()


def find_valid_column_names(s: pd.DataFrame) -> list:
    s = s.copy()
    valid_columns = s[s["0"] == "I"].iloc[0].dropna()
    valid_columns = valid_columns.drop("table_num")
    return valid_columns


def reassign_columns(s: pd.DataFrame, valid_columns: list) -> pd.DataFrame:
    s = s.copy()
    s = s.iloc[:, : len(valid_columns)]
    s.columns = valid_columns
    return s


def remove_IC_column(s: pd.DataFrame) -> pd.DataFrame:
    s = s.copy()
    s = s[s["I"] != "I"]
    s = s[s["I"] != "C"]
    return s


def DispatchIS_Reports(file, name) -> pd.DataFrame:
    max_columns = get_maximum_column_count(file)
    df = read_csv(file, max_columns)
    df = label_table_splits(df)
    s = filter_table_by_name(df, name)
    valid_columns = find_valid_column_names(s)
    s = reassign_columns(s, valid_columns)
    s = remove_IC_column(s)
    return s
