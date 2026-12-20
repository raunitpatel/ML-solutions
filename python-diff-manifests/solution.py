def diff_manifests(old: dict[str, str], new: dict[str, str]) -> dict:
    """
    `old` and `new` map a file path to its content hash.

    Return {"added": [...], "removed": [...], "modified": [...]}, each a
    sorted list of paths:
      - added:    in `new` but not in `old`
      - removed:  in `old` but not in `new`
      - modified: in both, with different hashes
    Paths with identical hashes appear nowhere.
    """
    added  = []
    removed = []
    modified = []
    for p,h in old.items():
        if p not in new.keys():
            removed.append(p)
        elif p in new.keys():
            if new[p]!=h:
                modified.append(p)

    for p,h in new.items():
        if p not in old.keys():
            added.append(p)

    added.sort()
    removed.sort()
    modified.sort()

    return {
        "added": added,
        "removed": removed,
        "modified": modified
    }
