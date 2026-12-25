def build_index(keys: list, fanout: int) -> list:
    """
    keys: sorted list of distinct ints; fanout >= 2 entries per page.

    Returns `levels`, from the leaf level to the root. Level 0 cuts keys
    into pages of up to `fanout` keys. Each higher level has one page for
    each group of up to `fanout` consecutive pages of the level below,
    holding the smallest key of each of those child pages. The last level
    has exactly one page (the root). Empty keys give [[[]]].
    """
    if not keys:
        return [[[]]]

    level = []
    for i in range(0,len(keys),fanout):
        level.append(keys[i:i+fanout])
        
    levels = [level]

    while len(level) > 1:
        next_level = []
        for i in range(0,len(level), fanout):
            group = level[i : i + fanout]
            next_level.append([page[0] for page in group])

        levels.append(next_level)
        level = next_level

    return levels


def _descend(levels: list, key: int) -> tuple:
    child = 0
    for depth in range(len(levels) - 1, 0, -1):
        page = levels[depth][child]
        chosen = 0
        for position, entry in enumerate(page):
            if entry<= key:
                chosen = position
            else:
                break 

        fanout_offset = child * _fanout(levels)
        child = fanout_offset + chosen

    return child, len(levels)
    
def _fanout(levels: list) -> int:
    # The widest page anywhere is the fanout used to build the index.
    return max(len(page) for level in levels for page in level) if levels[0][0] else 1


def search(levels: list, key: int) -> tuple:
    """
    Descends from the root; at each non-leaf page follow the child whose
    entry is the last one <= key (the first child if key is smaller than
    all). Returns (found, pages_read) with one page read per level.
    """
    leaf_index, pages_read = _descend(levels, key)
    return key in levels[0][leaf_index], pages_read


def range_scan(levels: list, low: int, high: int) -> tuple:
    """
    Descends to the leaf page for `low`, then reads leaf pages left to
    right until a key above `high` is seen or the leaves run out.
    Returns (keys_in_range, pages_read): pages_read counts the descent
    plus every leaf page read after the first.
    """
    leaf_index, pages_read = _descend(levels, low)
    found = []
    leaves = levels[0]
    while leaf_index < len(leaves):
        for key in leaves[leaf_index]:
            if key > high:
                return found, pages_read
            if key >= low:
                found.append(key)
        leaf_index += 1
        if leaf_index < len(leaves):
            pages_read += 1
    return found, pages_read


def index_height(num_keys: int, fanout: int) -> int:
    """
    Returns the number of levels build_index would produce, by repeated
    division: 1 when num_keys <= fanout (including 0).
    """
    pages = max(1, -(-num_keys // fanout))
    height = 1
    while pages > 1:
        pages = -(-pages // fanout)
        height += 1
    return height
