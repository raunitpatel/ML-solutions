import hashlib


def store_put(store: dict[str, bytes], data: bytes) -> str:
    """
    Save `data` in `store` (a dict mapping digest -> bytes) under its
    SHA-256 hex digest and return that digest. If the digest is already
    present, leave the store unchanged.
    """
    hasher = hashlib.sha256()
    hasher.update(data)
    digest = hasher.hexdigest()

    if digest not in store.keys():
        store[digest]=data

    return digest


def dedupe_stats(blobs: list[bytes]) -> dict:
    """
    Put every blob into a fresh store with `store_put`, then return
      {"total_bytes": sum of the lengths of all blobs given,
       "stored_bytes": sum of the lengths of the blobs actually stored,
       "unique": the number of distinct blobs stored}
    """
    unique = 0
    total_bytes = 0
    stored_bytes = 0
    store = {}
    for b in blobs:
        store_put(store,b)
        total_bytes +=len(b)

    unique = len(store)
    stored_bytes = sum(len(a) for a in store.values())
    return {
        "total_bytes": total_bytes,
        "stored_bytes": stored_bytes,
        "unique": unique
    }
