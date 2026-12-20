import pandas as pd


def parse_dates(s: pd.Series) -> pd.Series:
    """Parse 'YYYY-MM-DD' text to datetimes; anything invalid becomes NaT."""
    return pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")


def calendar_features(dates: pd.Series) -> pd.DataFrame:
    """Columns year, month, dayofweek (Mon=0), is_weekend, with dates's index."""
    return pd.DataFrame({
        "year": dates.dt.year,
        "month": dates.dt.month,
        "dayofweek": dates.dt.dayofweek,
        "is_weekend": dates.dt.dayofweek.isin([5, 6]),
    }, index=dates.index)


def monthly_total(df: pd.DataFrame, date_col: str, value_col: str) -> pd.Series:
    """
    Sum of value_col per calendar month, indexed by month start, every month
    from first to last (empty months = 0), named value_col.
    """
    dates = pd.to_datetime(df[date_col], format="%Y-%m-%d", errors="coerce")
    valid = dates.notna()

    values = df.loc[valid, value_col].set_axis(dates[valid])
    return values.resample("MS").sum()


def rolling_average(s: pd.Series, window: int) -> pd.Series:
    """Mean of each value and the window-1 before it; first window-1 are NaN."""
    return s.rolling(window).mean()


def days_between(start: pd.Series, end: pd.Series) -> pd.Series:
    """Whole days from start to end (integer Series, negative if end is earlier)."""
    return (end - start).dt.days.astype(int)
