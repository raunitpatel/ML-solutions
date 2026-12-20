def _version_key(version: str) -> tuple:
    parts = [int(p) for p in version.split(".")]  
    while parts and parts[-1] == 0:               
        parts.pop()
    return tuple(parts)


def stale_packages(declared: dict[str, str], locked: dict[str, str]) -> list[str]:
    """
    `declared` maps package name -> minimum allowed version ("2.0",
    "1.10.3", ...), meaning "version >= minimum".
    `locked` maps package name -> the one exact locked version.

    Return the sorted names of declared packages that the lock does NOT
    satisfy: the package is missing from `locked`, or its locked version
    is lower than the declared minimum.

    Versions are dotted integers compared numerically per component
    ("1.10" > "1.9"), and "1.2" equals "1.2.0".
    Packages in `locked` that are not declared (transitive dependencies)
    are ignored. Return [] when the lock is current.
    """
    ls = []
    for a, b in declared.items():                 
        if a not in locked:                       
            ls.append(a)
            continue
        if _version_key(locked[a]) < _version_key(b):
            ls.append(a)

    return sorted(ls)
