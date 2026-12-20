import pandas as pd


def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    """
    Only columns with missing values; columns n_missing (int) and pct (rounded
    to 1 decimal). Ordered by n_missing descending, ties by column name.
    """
    rows = df.shape[0]
    table = pd.DataFrame(columns = ["n_missing", "pct"])
    for col in df.columns:
        count = df[col].isna().sum()
        if count == 0:
            continue

        table.loc[col,"n_missing"] = count
        table.loc[col, "pct"] = round(100 * count / rows, 1)

    return table.sort_index().sort_values(
        "n_missing", ascending=False, kind="stable"
    )

def fill_group_median(df: pd.DataFrame, key: str, column: str) -> pd.Series:
    """
    df[column] with each missing value replaced by the median of the known
    values in its group; whole-column median if the group has none or the key
    is missing. Float Series with df's index.
    """
    values = df[column].copy()
    group_medians = values.groupby(df[key], dropna=True).transform("median")
    filled = values.fillna(group_medians)
    return filled.fillna(values.median())


def forward_fill_limit(s: pd.Series, limit: int) -> pd.Series:
    """Carry the last known value forward into at most `limit` missing positions."""
    if limit == 0:
        return s.copy()
    return s.ffill(limit=limit)


def drop_sparse_columns(df: pd.DataFrame, max_missing_fraction: float) -> pd.DataFrame:
    """Drop columns whose missing fraction is greater than max_missing_fraction."""
    report = missing_report(df)
    for idx in report.index:
        if report.loc[idx, "n_missing"]/df.shape[0] > max_missing_fraction:
            df = df.drop(columns = idx)

    return df

def fill_with_indicator(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    A copy with `column` filled by its median and a new boolean column
    "<column>_was_missing" (last) marking the filled rows.
    """
    out = df.copy()
    out[column + "_was_missing"] = df[column].isna()
    out[column] = df[column].fillna(df[column].median())
    return out
