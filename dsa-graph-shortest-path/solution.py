from heapq import heappop, heappush

def solve(n: int, edges: list[list[int]], source: int) -> list[int]:
    """
    n: number of cities, numbered 0..n-1
    edges: one-way roads [u, v, w] from u to v of length w (w >= 0)
    source: the city to start from

    Returns:
        A list of n shortest distances from source. Use -1 for a city that
        cannot be reached. dist[source] is 0.
        Aim for O((n + E) log n) time.
    """
    dist = [float("inf") for vertex in range(n)]
    dist[source] = 0
    heap = [(0, source)]

    graph = [[] for i in range(n)]
    
    for a,b,w in edges:
        graph[a].append([b,w])
    

    while heap:
        distance, vertex = heappop(heap)
        
        if distance > dist[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            new_distance = distance + weight

            if new_distance < dist[neighbor]:
                dist[neighbor] = new_distance
                heappush(heap, (new_distance, neighbor))
    
    return [-1 if distance == float("inf") else distance for distance in dist]
