import pandas as pd


def in_range(df: pd.DataFrame, column: str, low, high) -> pd.DataFrame:
    """Rows where low <= df[column] <= high. NaN rows are dropped."""
    # TODO: Build the mask and select the rows.
    mask = (df[column] >=low) & (df[column]<=high)
    return df.loc[mask]


def from_cities_and_old_enough(df: pd.DataFrame, cities, min_age) -> pd.DataFrame:
    """Rows whose city is in `cities` AND whose age >= min_age."""
    return df[(df["city"].isin(cities)) & (df["age"]>=min_age)]


def any_extreme(df: pd.DataFrame, column: str, low, high) -> pd.DataFrame:
    """Rows where column < low OR column > high. NaN is not extreme (dropped)."""
    return df[(df[column]<low) | (df[column]>high)]


def exclude_values(df: pd.DataFrame, column: str, values) -> pd.DataFrame:
    """Rows whose column is NOT in `values`. A NaN row is kept."""
    return df[~df[column].isin(values)]


def complete_rows(df: pd.DataFrame, columns) -> pd.DataFrame:
    """Rows with no missing value in any of the listed columns."""
    return df[df[columns].notna().all(axis=1)]
