import hashlib


def build_manifest(files: dict[str, bytes]) -> dict:
    """
    `files` maps a relative path to that file's bytes.

    Return a dict with:
      "entries": a list of {"path": path, "sha256": hex digest of the
                 file's bytes}, sorted by path
      "nfiles":  the number of files
      "size":    the total number of bytes across all files
      "digest":  the SHA-256 hex digest of this exact text, encoded as
                 UTF-8: one line "<path>\t<sha256>" per entry, in sorted
                 order, joined with "\n" (no trailing newline).
                 An empty directory hashes the empty string.
    """
    pass
    sorted_files = sorted(files.items())
    nfiles = 0
    size = 0
    entries = []
    lines = []
    for f,b in sorted_files:
        hasher = hashlib.sha256()
        hasher.update(b)
        digest = hasher.hexdigest()
        entries.append({"path": f, "sha256": digest})
        nfiles+=1
        size+=len(b)
        lines.append(f"{f}\t{digest}")

    dig = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()

    return {
        "entries": entries,
        "nfiles": nfiles,
        "size": size,
        "digest": dig
    }
