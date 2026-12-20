def check_hash_mode(requirements: list[dict]) -> list[str]:
    """
    Each requirement is a dict with keys "name", "spec" (e.g. "==1.2.3",
    ">=2.0", or "") and "hashes" (a possibly empty list of strings).

    Hash-checking mode is ACTIVE if at least one requirement has a
    non-empty "hashes" list. If it is not active, return [].

    If it is active, every requirement must be:
      - pinned: its spec starts with "==" and contains no "*"
      - hashed: its "hashes" list is non-empty
    Return one error string per violation, in the form
      "<name>: not pinned"   or   "<name>: missing hash"
    ordered by requirement name, and for one requirement "not pinned"
    before "missing hash". Return [] when there are no violations.
    """
    if not any(d["hashes"] for d in requirements):
        return []
        
    ls = []
    for d in sorted(requirements, key=lambda r: r["name"]):
        if not d["spec"].startswith("==") or "*" in d["spec"]:
            ls.append(f"{d["name"]}: not pinned")
        if not d["hashes"]:
            ls.append(f"{d["name"]}: missing hash")
            
    return ls
