class UnionFind:
    def __init__(self, vertices):
        self.parent = {vertex: vertex for vertex in vertices}
        self.size = {vertex: 1 for vertex in vertices}

    def find(self, vertex):
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(self.parent[vertex])
        return self.parent[vertex]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False  # Already in the same group

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True  # Two groups were merged

def solve(n: int, edges: list[list[int]]) -> bool:
    """
    n: number of nodes, numbered 0..n-1
    edges: undirected edges [a, b]; repeated edges and self-loops are possible

    Returns:
        True if the graph contains a cycle, False otherwise. A self-loop or
        a repeated edge counts as a cycle. Aim for near O(E) time.
    """
    groups = UnionFind([i for i in range(n)])

    for a,b in edges:
        if not groups.union(a,b):
            return True

    return False
