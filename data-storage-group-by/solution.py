from collections.abc import Callable
from typing import Any
import pandas as pd


def group_by(rows: list, keys: list, aggregations: dict) -> list:
    """
    rows: list of dicts
    keys: non-empty list of column names defining the group
    aggregations: {output_name: (column, function_name)} with function_name
        in "count", "sum", "mean", "min", "max"

    Returns a list of dicts, one per distinct tuple of key values, sorted
    ascending by that tuple. Each dict holds the key columns, then the
    aggregates in the order given. Aggregates skip None values; "count"
    counts every row; a group with no non-None values gives None for sum,
    mean, min and max. Unknown function names raise ValueError. An empty
    table returns [].
    """
    operations = {
        "count": "size",
        "sum": lambda values: values.sum(min_count=1),
        "mean": "mean",
        "min": "min",
        "max": "max",
    }
    if not rows:
        return []
        
    named_aggs = {}
    for output_name, (column, function_name) in aggregations.items():
        if function_name not in operations:
            raise ValueError
        named_aggs[output_name] = (column, operations[function_name])
        
    df = pd.DataFrame(rows)
    grouped = df.groupby(keys,sort=True,dropna = False)

    if named_aggs:
        result = grouped.agg(**named_aggs).reset_index()
    else:
        result = grouped.size().index.to_frame(index=False)

    return result.astype(object).where(result.notna(), None).to_dict("records")
    
    


def having(groups: list, predicate: Callable[..., Any]) -> list:
    """Returns the groups for which predicate(group) is true, in order."""
    return [group for group in groups if predicate(group)]


def count_distinct(rows: list, column: str) -> int:
    """Returns the number of different non-None values in `column`."""
    values = set()
    for row in rows:
        value = row[column]
        if value is not None:
            values.add(value)
    return len(values)
