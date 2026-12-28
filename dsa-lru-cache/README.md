# LRU Cache (Least Recently Used)

Intermediate | dsa

### The problem

A cache holds a limited number of items. When it is full and a new item arrives, it must throw away the one that was **used least recently**. Implement the class `LRUCache`; the class and signatures are already in the editor.

- `LRUCache(capacity)`: an empty cache that holds at most `capacity` keys.
- `get(key)`: return the value for `key`, or `-1` if it is not in the cache. A successful `get` counts as a use of that key.
- `put(key, value)`: store the pair. If the key already exists, update its value; that also counts as a use. If adding a new key makes the cache hold more than `capacity` keys, remove the least recently used key.

Both `get` and `put` must run in O(1) time on average.

### Examples

```python
c = LRUCache(2)
c.put(1, 1)
c.put(2, 2)
c.get(1)       # 1   (key 1 is now the most recently used)
c.put(3, 3)    # cache is full, evicts key 2
c.get(2)       # -1
c.put(4, 4)    # evicts key 1
c.get(1)       # -1
c.get(3)       # 3
c.get(4)       # 4
```

### Constraints

- `1 <= capacity <= 3000`.
- Keys and values are integers. Values are never negative, so `-1` is a safe "missing" marker.
- Up to 200 000 operations.
- A list that you search or reorder on every call is too slow: each operation must be O(1).

### Hints

<details>
<summary>Hint 1</summary>

You need two things at once: find a key instantly (a dictionary) and know which key is the oldest (an ordering you can change in O(1)).

</details>

<details>
<summary>Hint 2</summary>

Keep the keys in a doubly linked list, most recent at one end, and a dictionary from key to its list node. A use moves the node to the front; eviction removes the node at the back. Sentinel head and tail nodes remove the edge cases. Python's `OrderedDict` also does this, if you want the shorter route.

</details>
