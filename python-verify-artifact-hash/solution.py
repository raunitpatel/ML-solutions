import hashlib
import hmac

_SUPPORTED = ("sha256", "sha384", "sha512")


def verify_artifact(data: bytes, allowed: list[str]) -> bool:
    """
    `allowed` holds entries of the form "<algorithm>:<hex digest>",
    e.g. "sha256:2cf24d...". Supported algorithms: sha256, sha384, sha512.

    Return True if the digest of `data` matches ANY allowed entry
    (hex digits compare case-insensitively), otherwise False.
    An empty `allowed` list returns False.

    Raise ValueError if ANY entry is malformed (no ":" separator) or uses
    an unsupported algorithm, even if an earlier entry would have matched.
    Compare digests with hmac.compare_digest.
    """
    is_valid=False
    for a in allowed:
        x = a.split(":")
        if len(x) !=2:
            raise ValueError
        
        x[0] = x[0].lower()
        x[1] = x[1].lower()
        
        if x[0] not in _SUPPORTED:
            raise ValueError
            
        for d in data:
            computed_digest = hashlib.new(x[0], data).hexdigest()
        
            if hmac.compare_digest(x[1], computed_digest):
                is_valid = True
    return is_valid
