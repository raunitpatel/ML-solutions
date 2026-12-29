from collections import deque

def solve(n: int, edges: list[list[int]]) -> list[int]:
    """
    n: number of tasks, numbered 0..n-1
    edges: [a, b] means task a must come before task b

    Returns:
        A list containing every task once, in an order that respects all
        edges, or [] if the dependencies contain a cycle. Any valid order
        is accepted. Aim for O(n + E) time.
    """
    indegree = [0 for i in range(n)]

    adj = [[] for i in range(n)]
    
    
    for a,b in edges:
        indegree[b] +=1
        adj[a].append(b)

    visited = set()
    queue = deque()

    for i in range(n):
        if indegree[i] == 0:
            queue.append(i)

    ans = []

    while queue:
        node = queue.popleft()

        ans.append(node)

        for val in adj[node]:
            indegree[val]-=1
            if indegree[val] == 0:
                queue.append(val)

    if len(ans) < n:
        return []
    return ans
