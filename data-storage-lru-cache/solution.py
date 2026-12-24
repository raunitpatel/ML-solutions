from typing import Any
import numpy as np

class Node:
    def __init__(self, key = None, value = None):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:
    """
    A least-recently-used cache with O(1) get and put, built from a dict
    and a doubly linked list you write yourself. Do not use OrderedDict.
    """

    def __init__(self, capacity: int) -> None:
        """capacity >= 1 is the maximum number of entries."""
        self.capacity = capacity
        self.nodes = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int | np.ndarray | str) -> Any | None:
        """
        Returns the value and marks the key most recently used. Returns
        None, changing nothing, if the key is absent.
        """
        node = self.nodes.get(key)
        if node is None:
            return None

        node.prev.next = node.next
        node.next.prev = node.prev

        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

        return node.value

    def put(self, key: int | np.ndarray | str, value: Any) -> None:
        """
        Stores key -> value as the most recently used entry. Replaces the
        value of an existing key. If a NEW key would exceed the capacity,
        evicts the least recently used entry first.
        """
        node = self.nodes.get(key)
        if node is not None:
            node.value = value
            
            node.prev.next = node.next
            node.next.prev = node.prev

            node.prev = self.head
            node.next = self.head.next
            self.head.next.prev = node
            self.head.next = node

            return

        node = Node(key,value)
        self.nodes[key] = node

        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

        if len(self.nodes) > self.capacity:
            oldest = self.tail.prev

            oldest.prev.next = self.tail
            self.tail.prev = oldest.prev
            del self.nodes[oldest.key]
            

        

    def __len__(self) -> int:
        """Returns the number of entries."""
        return len(self.nodes)

    def keys_by_recency(self) -> list:
        """Returns all keys from most to least recently used."""
        keys = []
        node = self.head.next
        while node is not self.tail:
            keys.append(node.key)
            node = node.next

        return keys
