def nested_loop_join(left: list, right: list, key: str) -> list:
    """
    Inner join on left[key] == right[key]. Each output row is
    {**left_row, **right_row} (right wins on a name clash). Output is in
    left-table order, and for each left row its matches in right-table
    order.
    """
    output = []
    for r in left:
        for rr in right:
            if r[key] == rr[key]:
                output.append({**r, **rr})

    return output


def hash_join(left: list, right: list, key: str) -> list:
    """
    Same result and order as nested_loop_join, but build a dict from key
    to the list of right rows (in right-table order) and probe it once
    per left row. Do not compare every pair.
    """
    dic = {}
    for row in right:
        dic.setdefault(row[key],[]).append(row)

    output = []
    for r in left:
        for rr in dic.get(r[key], []):
            output.append({**r, **rr})

    return output

def sort_merge_join(left: list, right: list, key: str) -> list:
    """
    Same rows as the other joins, ordered by key ascending, then by left
    order, then by right order. Stably sort each side once by key, then
    advance two positions through them. Do not compare every pair.
    """
    left_sorted = sorted(left, key=lambda row: row[key])
    right_sorted = sorted(right, key=lambda row: row[key])
    result = []
    i = j = 0
    while i < len(left_sorted) and j < len(right_sorted):
        left_key, right_key = left_sorted[i][key], right_sorted[j][key]
        if left_key < right_key:
            i += 1
        elif left_key > right_key:
            j += 1
        else:
            i_end = i
            while i_end < len(left_sorted) and left_sorted[i_end][key] == left_key:
                i_end += 1
            j_end = j
            while j_end < len(right_sorted) and right_sorted[j_end][key] == right_key:
                j_end += 1
            for left_row in left_sorted[i:i_end]:
                for right_row in right_sorted[j:j_end]:
                    result.append({**left_row, **right_row})
            i, j = i_end, j_end
    return result
