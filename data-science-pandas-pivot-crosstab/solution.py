import pandas as pd


def revenue_pivot(df: pd.DataFrame) -> pd.DataFrame:
    """
    Regions down, quarters across, each cell the sum of `revenue` (0 when
    there is no row). Both axes sorted ascending.
    """
    return df.pivot_table(index="region", columns="quarter", values="revenue", aggfunc="sum", fill_value=0,sort=True,)


def add_totals(grid: pd.DataFrame) -> pd.DataFrame:
    """
    A new grid with a "Total" row (column sums) and a "Total" column (row sums),
    including the grand total in the corner. The input is not changed.
    """
    result = grid.copy()
    result["Total"] = result.sum(axis=1)
    result.loc["Total"] = result.sum(axis=0)
    return result


def count_table(df: pd.DataFrame, row: str, col: str) -> pd.DataFrame:
    """Counts of rows for every pair of values of `row` (down) and `col` (across)."""
    return pd.crosstab(df[row], df[col])


def row_percentages(table: pd.DataFrame) -> pd.DataFrame:
    """Each cell as a percentage of its row total (rows sum to 100); zero rows -> NaN."""
    totals = table.sum(axis=1)
    totals = totals.where(totals != 0)
    return table.div(totals, axis="index") * 100

def to_long(wide: pd.DataFrame, id_col: str, var_name: str, value_name: str) -> pd.DataFrame:
    """
    Melt all columns except id_col. Columns: id_col, var_name, value_name.
    Ordered by id (original row order) then original column order; fresh index.
    """
    long = wide.reset_index(drop=True).melt(
        id_vars=id_col,
        var_name=var_name,
        value_name=value_name,
        ignore_index=False,
    )
    return long.sort_index(kind="stable").reset_index(drop=True)
