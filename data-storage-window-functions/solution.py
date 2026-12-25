import pandas as pd

def running_sum(values: list, partitions: list) -> list:
    """
    Entry i is the sum of values[j] over rows j <= i that have the same
    partition as row i. Rows are in window order.
    """
    totals = {}
    result = []

    for value, partition in zip(values, partitions):
        totals[partition] = totals.get(partition, 0) + value
        result.append(totals[partition])

    return result


def rank(values: list, partitions: list) -> list:
    """
    Entry i is 1 + the number of rows in the same partition with a
    strictly larger value. Ties share a rank and the next rank is
    skipped (9, 9, 7 -> 1, 1, 3).
    """
    result = []
    for value, partition in zip(values, partitions):
        larger = sum(1 for v, p in zip(values, partitions) if p == partition and v > value)
        result.append(1 + larger)
    return result


def lag(values: list, partitions: list, offset: int, default: None | int | None=None) -> list:
    """
    Entry i is the value `offset` rows earlier within the same partition
    (offset >= 1), or `default` if there is no such row.
    """
    seen = {}
    result = []
    for value, partition in zip(values, partitions):
        history = seen.setdefault(partition, [])
        position = len(history) - offset
        result.append(history[position] if position >= 0 else default)
        history.append(value)
    return result

def moving_average(values: list, window: int) -> list:
    """
    Entry i is the mean of values[max(0, i - window + 1) : i + 1] as a
    float, so early entries average over fewer values. Ignores
    partitions. window >= 1.
    """
    result = []
    for i in range(len(values)):
        chunk = values[max(0, i - window + 1) : i + 1]
        result.append(sum(chunk) / len(chunk))
    return result
