def sync_plan(locked: dict[str, str], installed: dict[str, str], exact: bool = True) -> dict:
    """
    `locked` and `installed` both map package name -> exact version.

    Return {"install": [...], "remove": [...]} with sorted name lists:
      - "install": names in `locked` that are missing from `installed`
        or installed at a different version than locked
      - "remove": when `exact` is True, names in `installed` that are
        not in `locked`; when `exact` is False, always empty
    """
    install = []
    remove = []
    
    for pack, vers in installed.items():
        if pack not in locked:
            if exact:
                remove.append(pack)
        elif pack in locked and locked[pack] != vers:
            install.append(pack)

    for pack,vers in locked.items():
        if pack not in installed:
            install.append(pack)

    return {
        "install": sorted(install),
        "remove": sorted(remove)
    }
