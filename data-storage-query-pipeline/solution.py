from collections.abc import Callable
from typing import Any


def scan(table: list) -> None:
    """A generator: yields the rows of the list in order."""
    for row in table:
        yield row


def filter_rows(rows: Any, predicate: Callable[..., Any]) -> None:
    """A generator: yields only the rows for which predicate(row) is true."""
    for row in rows:
        if predicate(row):
            yield row


def project(rows: Any, columns: list) -> None:
    """
    A generator: yields a NEW dict per row with only `columns`, in the
    order listed.
    """
    for row in rows:
        yield {column: row[column] for column in columns}


def order_by(rows: list, column: str, descending: bool = False) -> None:
    """
    A blocking operator: reads ALL input first, then yields the rows
    sorted by row[column] (stable, also when descending). Rows whose
    value is None come last in both directions.
    """
    collected = list(rows)
    present = [row for row in collected if row[column] is not None]
    missing = [row for row in collected if row[column] is None]
    for row in sorted(present, key=lambda r: r[column], reverse=descending):
        yield row
    for row in missing:
        yield row


def limit(rows: Any, n: int) -> Any:
    """
    A generator: yields at most n rows and stops WITHOUT pulling another
    row from its input once n have been yielded (n <= 0 pulls none).
    """
    if n <= 0:
        return
    produced = 0
    for row in rows:
        yield row
        produced += 1
        if produced >= n:
            return


def run_query(table: list, where: Callable[..., Any] | None=None, columns: None | list[str] | None=None, order_column: None | str | None=None, descending: bool = False, row_limit: None | int | None=None) -> list:
    """
    Returns a list. Order of steps: scan, filter (if where is not None),
    sort (if order_column is not None), limit (if row_limit is not None),
    project (if columns is not None).
    """
    stream = scan(table)
    if where is not None:
        stream = filter_rows(stream, where)
    if order_column is not None:
        stream = order_by(stream, order_column, descending)
    if row_limit is not None:
        stream = limit(stream, row_limit)
    if columns is not None:
        stream = project(stream, columns)
    return list(stream)
