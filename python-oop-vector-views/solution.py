import math


class Vector:
    """
    A one-dimensional sequence of numbers that can be a view onto
    shared data.

    __init__(self, buffer, indices=None):
        Store `buffer` (a list; do NOT copy it) in self.buffer.
        Store `indices` (a range of buffer positions) in
        self.indices; if None, use range(len(buffer)).

    __len__(self):
        Number of positions exposed.

    __getitem__(self, key):
        int   -> the element at that position of the view
                 (negative allowed; out of range raises
                 IndexError).
        slice -> a NEW Vector that is a VIEW of the same buffer
                 (indices = self.indices[key]).

    __setitem__(self, key, value):
        int   -> write `value` into the buffer at that position.
        slice -> `value` is either a single number, written to
                 EVERY selected position, or a sequence (anything
                 with a length) whose elements are written to the
                 selected positions in order. Take a snapshot
                 list of a sequence value BEFORE writing, so
                 overlapping source and target cannot corrupt
                 each other. The lengths must match for a
                 sequence value.
        Writes go into the buffer and are visible through every
        view of it.

    to_list(self):
        A NEW list of the exposed values.

    copy(self):
        A NEW Vector that owns a NEW buffer holding the exposed
        values (independent of this one).

    map(self, func):
        A NEW Vector (new buffer) holding func(x) for every
        exposed x.

    __add__(self, other):
        `other` is either a number (add it to every element) or a
        sequence with a length, such as another Vector or a list
        (add element-wise; equal lengths). Return a NEW Vector
        with a NEW buffer. Decide scalar vs sequence with
        hasattr(other, "__len__"), not isinstance.

    __radd__(self, other):
        Return self + other, so sum([...vectors...]) works.

    normalize_(self, eps=1e-5):
        Layer-normalize the exposed values IN PLACE: with
        mean = sum/n and variance = sum((x - mean)**2)/n, write
        (x - mean) / sqrt(variance + eps) back into the buffer
        at the exposed positions. Positions outside the view are
        untouched. Return self. An empty view does nothing.

    __repr__(self):
        "Vector(" + repr(self.to_list()) + ")",
        for example "Vector([1, 2, 3])".
    """

    def __init__(self, buffer, indices=None):
        self.buffer = buffer
        self.indices = range(len(buffer)) if indices is None else indices


    def __len__(self):
        return len(self.indices)

    def __getitem__(self, key):
        if isinstance(key, int):
            return self.buffer[self.indices[key]]
        if isinstance(key, slice):
            return Vector(self.buffer, self.indices[key])

    def __setitem__(self, key, value):
        if isinstance(key, int):
            self.buffer[self.indices[key]] = value
        elif isinstance(key, slice):
            target_indices = self.indices[key]
            if hasattr(value, "__len__"):
                snapshot = list(value)
                if len(snapshot) != len(target_indices):
                    raise ValueError("Slice assignment length mismatch")
                for idx, val in zip(target_indices, snapshot):
                    self.buffer[idx] = val
            else:
                for idx in target_indices:
                    self.buffer[idx] = value
        else:
            raise TypeError("Vector indices must be integers or slices")

    def to_list(self):
        return [self.buffer[i] for i in self.indices]

    def copy(self):
        return Vector(self.to_list())

    def map(self, func):
        return Vector([func(self.buffer[i]) for i in self.indices])

    def __add__(self, other):
        if hasattr(other, "__len__"):
            if len(self) != len(other):
                raise ValueError("Vector addition length mismatch")
            return Vector([a + b for a, b in zip(self, other)])
        return Vector([x + other for x in self])

    def __radd__(self, other):
        return self + other

    def normalize_(self, eps=1e-5):
        n = len(self)
        if n == 0:
            return self
        vals = self.to_list()
        mean = sum(vals) / n
        variance = sum((x - mean) ** 2 for x in vals) / n
        denom = math.sqrt(variance + eps)
        for i in self.indices:
            self.buffer[i] = (self.buffer[i] - mean) / denom
        return self

    def __repr__(self):
        return f"Vector({self.to_list()!r})"
