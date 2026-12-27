class Node:
    def __init__(self):
        self.isleaf = False
        self.children = [None] *26
        

class Trie:
    """A prefix tree for words made of lowercase letters a-z."""

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        """Add word to the trie."""
        curr = self.root
        
        for ch in word:
            pos = ord(ch) - ord('a')
            if curr.children[pos] == None:
                new_node = Node()
                curr.children[pos] = new_node

            curr = curr.children[pos]

        curr.isleaf = True
        

    def search(self, word: str) -> bool:
        """Return True only if word was inserted as a complete word."""
        curr = self.root
        for ch in word:
            pos = ord(ch) - ord('a')
            if curr.children[pos] == None:
                return False

            curr = curr.children[pos]

        if curr.isleaf:
            return True

        return False

    def startsWith(self, prefix: str) -> bool:
        """Return True if any inserted word starts with prefix."""
        curr = self.root
        for ch in prefix:
            pos = ord(ch) - ord('a')
            if curr.children[pos] == None:
                return False

            curr = curr.children[pos]

        return True
