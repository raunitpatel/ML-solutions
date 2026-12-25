def rows_to_columns(rows: list) -> dict:
    """
    rows: list of dicts with the same keys in the same order.
    Returns {column_name: list of that column's values in row order},
    columns in key order. An empty list gives {}.
    """
    if not rows:
        return {}
        
    result = {}

    for name in rows[0]:
        column_values = []
    
        for row in rows:
            column_values.append(row[name])
    
        result[name] = column_values
    
    return result


def columns_to_rows(columns: dict) -> list:
    """
    Inverse of rows_to_columns: returns a list of row dicts with keys in
    the order of `columns`. An empty table gives [].
    """
    if not columns:
        return []

    names = list(columns)
    row_count = len(columns[names[0]])
    rows = []

    for i in range(row_count):
        row = {}
        for name in names:
            row[name] = columns[name][i]
        rows.append(row)

    return rows


def run_length_encode(values: list) -> list:
    """
    Returns a list of (value, count) pairs, one per run of equal
    consecutive values, in order. An empty list gives [].
    """
    pairs = []
    for value in values:
        if pairs and pairs[-1][0] == value:
            pairs[-1] = (value, pairs[-1][1] + 1)
        else:
            pairs.append((value, 1))
    return pairs


def run_length_decode(pairs: list) -> list:
    """Returns the original list from (value, count) pairs."""
    values = []
    for value, count in pairs:
        values.extend([value] * count)
    return values


def bytes_scanned(layout: str, num_rows: int, num_columns: int, columns_needed: int, value_bytes: int) -> int:
    """
    "row": every value of every row must be read:
        num_rows * num_columns * value_bytes.
    "column": only the needed columns are read:
        num_rows * columns_needed * value_bytes.
    Any other layout raises ValueError.
    """
    if layout == "row":
        return int(num_rows * num_columns * value_bytes)
    if layout == "column":
        return int(num_rows * columns_needed * value_bytes)
    raise ValueError(f"unknown layout {layout!r}")
