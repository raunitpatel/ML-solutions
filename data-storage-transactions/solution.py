from typing import Any

_DELETED = object()

class TransactionalStore:
    """
    An in-memory key-value store with nested transactions. Keep only the
    changes made at each level; do not copy the whole store on begin().
    """

    def __init__(self) -> None:
        """Starts empty with no transaction open."""
        self.data = {}
        self.layers = []

    def set(self, key: str, value: int) -> None:
        """Stores key -> value in the innermost open transaction (or permanently)."""
        if self.layers:
            self.layers[-1][key] = value

        else:
            self.data[key] = value

    def get(self, key: str) -> Any:
        """
        Returns the visible value: the innermost level that mentions the
        key decides. None if the key is absent or deleted.
        """
        for layer in reversed(self.layers):
            if key in layer:
                value = layer[key]
                return None if value is _DELETED else value

        if key in self.data:
            return self.data[key]
        else:
            return None

    def delete(self, key: str) -> None:
        """Hides the key. A missing key is not an error. Undone by rollback."""
        if self.layers:
            self.layers[-1][key] = _DELETED
        else:
            self.data.pop(key,None)

    def begin(self) -> None:
        """Opens a new, possibly nested, transaction."""
        self.layers.append({})

    def commit(self) -> None:
        """
        Merges the innermost transaction into its parent (or into the
        permanent data). Raises RuntimeError if none is open.
        """
        if not self.layers:
            raise RuntimeError
        top = self.layers.pop()
        if self.layers:
            self.layers[-1].update(top)
            return
        for key, value in top.items():
            if value is _DELETED:
                self.data.pop(key, None)
            else:
                self.data[key] = value

    def rollback(self) -> None:
        """Discards the innermost transaction. Raises RuntimeError if none is open."""
        if not self.layers:
            raise RuntimeError
        self.layers.pop()

    def __len__(self) -> int:
        """Returns the number of keys currently visible."""
        keys = set(self.data)
        for layer in self.layers:
            keys.update(layer)
        return sum(1 for key in keys if self.get(key) is not None) 


def transfer(store: TransactionalStore, source: str, target: str, amount: int) -> bool:
    """
    Inside one transaction, moves `amount` from the integer balance at
    `source` to `target`. If source has less than amount (a missing
    balance is 0), rolls back and returns False with nothing changed.
    Otherwise commits and returns True.
    """
    store.begin()
    balance = store.get(source) or 0
    if balance < amount:
        store.rollback()
        return False

    store.set(source, balance - amount)
    store.set(target, (store.get(target) or 0) + amount)
    store.commit()
    return True
