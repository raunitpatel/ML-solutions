from typing import Any
import numpy as np


class MinHeap:
    """A binary min-heap in a plain list. Do not use heapq."""

    def __init__(self) -> None:
        """Starts empty. The items live in the list `self.items`."""
        self.items = []


    def _shift_up(self, pos) ->None:
        while pos>0:
            parent = (pos - 1 ) // 2
            if self.items[parent] > self.items[pos]:
                a = self.items[parent]
                self.items[parent] = self.items[pos]
                self.items[pos] = a
                pos = parent
            else:
                break

    def _shift_down(self, pos) ->None:
        n = len(self.items)
        while True:
            child_1 = 2 * pos +1
            child_2 = 2 * pos +2
            smallest = self.items[pos]
            new_pos = pos
            if child_1 < n and self.items[child_1] < smallest:
                smallest = self.items[child_1]
                new_pos = child_1
            if child_2 < n and self.items[child_2] < smallest:
                smallest = self.items[child_2]
                new_pos = child_2

            if new_pos != pos:
                a = self.items[pos]
                self.items[pos] = self.items[new_pos]
                self.items[new_pos] = a
                pos = new_pos
            else:
                break

    def push(self, x: int | np.ndarray | tuple[int, str]) -> None:
        """Appends x and sifts it up while it is smaller than its parent."""
        if not self.items:
            self.items.append(x)
            return

        self.items.append(x)
        n = len(self.items)
        pos = n-1
        self._shift_up(pos)

    

    def pop(self) -> Any:
        """
        Removes and returns the smallest item. Moves the last item to the
        root and sifts it down toward the smaller child.
        Raises IndexError on an empty heap.
        """
        if not self.items :
            raise IndexError
            
        ans = self.items[0]
        self.items[0] = self.items[-1]
        self.items.pop()
        if self.items:
            pos = 0
            self._shift_down(pos)

        return ans
        

        return ans

    def peek(self) -> Any:
        """Returns the smallest item without removing it. IndexError if empty."""
        if not self.items :
            raise IndexError

        return self.items[0]

    def __len__(self) -> int:
        """Returns the number of items."""
        return len(self.items)


def heapify(values: list) -> MinHeap:
    """
    Returns a new MinHeap holding all of `values`, built by sifting down
    from the last parent to the root (not by n pushes). `values` must
    not be modified.
    """
    heap = MinHeap()
    heap.items = list(values)
    for i in range(len(heap.items) // 2 -1, -1, -1):
        heap._shift_down(i)

    return heap


def top_k(stream: list[int], k: int) -> list:
    """
    Consumes the iterable once and returns its k largest values in
    descending order, keeping a MinHeap of at most k items. Returns fewer
    if the stream is shorter, and [] when k <= 0.
    """
    if k<=0:
        return []

    heap = MinHeap()
    for v in stream:
        if len(heap) <k:
            heap.push(v)
        elif v > heap.peek():
            heap.pop()
            heap.push(v)

    result = []
    while len(heap):
        result.append(heap.pop())

    return result[::-1]


def merge_sorted(lists: list) -> list:
    """
    Merges several sorted lists into one sorted list using a heap that
    holds at most one entry per list. Ties keep the order of the lists.
    Do not sort the combined list.
    """
    heap = MinHeap()
    for index, values in enumerate(lists):
        if values:
            heap.push((values[0], index, 0))
    merged = []
    while len(heap):
        value, index, position = heap.pop()
        merged.append(value)
        if position + 1 < len(lists[index]):
            heap.push((lists[index][position + 1], index, position + 1))
    return merged
