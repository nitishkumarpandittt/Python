from heapq import heappop, heappush

# -------------------------------------------------------------------------
# 1. Dijkstra's Algorithm (Single Source Shortest Path for non-negative weights)
# Time Complexity: O((V + E) log V)
# Space Complexity: O(V + E)
# -------------------------------------------------------------------------
def dijkstra(n, edges, src, dest=None):
    adjList = [[] for _ in range(n)]

    for u, v, wt in edges:
        adjList[u].append([v, wt])
        adjList[v].append([u, wt])

    distance = [float("inf")] * n
    distance[src] = 0
    heap = []
    heappush(heap, (0, src))

    while heap:
        d, u = heappop(heap)

        if d > distance[u]:
            continue

        for v, wt in adjList[u]:
            if distance[u] + wt < distance[v]:
                distance[v] = distance[u] + wt
                heappush(heap, (distance[v], v))

    shortest_dist = distance[dest] if dest is not None else None
    return distance, shortest_dist


# -------------------------------------------------------------------------
# 2. Bellman Ford Algorithm (Single Source Shortest Path with negative weights)
# Time Complexity: O(V * E)
# Space Complexity: O(V)
# -------------------------------------------------------------------------
def bellmanFord(n, edges, src, dest=None):
    distance = [float("inf")] * n
    distance[src] = 0

    # Relax all edges (n - 1) times
    for _ in range(n - 1):
        for u, v, wt in edges:
            if distance[u] != float("inf") and distance[u] + wt < distance[v]:
                distance[v] = distance[u] + wt

    # Check for negative weight cycle
    for u, v, wt in edges:
        if distance[u] != float("inf") and distance[u] + wt < distance[v]:
            print("Negative weight cycle detected!")
            return None, None

    shortest_dist = distance[dest] if dest is not None else None
    return distance, shortest_dist


# -------------------------------------------------------------------------
# 3. Floyd Warshall Algorithm (All-Pairs Shortest Path)
# Time Complexity: O(V^3)
# Space Complexity: O(V^2)
# -------------------------------------------------------------------------
def floydWarshall(n, edges, src=None, dest=None):
    distMatrix = [[float("inf")] * n for _ in range(n)]

    for i in range(n):
        distMatrix[i][i] = 0

    for u, v, wt in edges:
        distMatrix[u][v] = wt
        distMatrix[v][u] = wt

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if distMatrix[i][k] + distMatrix[k][j] < distMatrix[i][j]:
                    distMatrix[i][j] = distMatrix[i][k] + distMatrix[k][j]

    shortest_dist = distMatrix[src][dest] if (src is not None and dest is not None) else None
    return distMatrix, shortest_dist


# -------------------------------------------------------------------------
# Main Function
# -------------------------------------------------------------------------
def main():
    # Number of vertices (0 to 4)
    n = 5
    src = 0
    dest = 4

    # Input graph: [u, v, weight]
    edges = [
        [0, 1, 4],
        [0, 2, 8],
        [1, 2, 2],
        [1, 3, 5],
        [2, 3, 5],
        [2, 4, 9],
        [3, 4, 4]
    ]

    # --- Commented function calls (simply uncomment to run) ---

    # dist_list, shortest_dist = dijkstra(n, edges, src, dest)
    # print("Dijkstra distances list:", dist_list)
    # print(f"Shortest distance from {src} to {dest}: {shortest_dist}")

    # dist_list, shortest_dist = bellmanFord(n, edges, src, dest)
    # print("Bellman Ford distances list:", dist_list)
    # print(f"Shortest distance from {src} to {dest}: {shortest_dist}")

    # matrix, shortest_dist = floydWarshall(n, edges, src, dest)
    # print("Floyd Warshall distance matrix:")
    # for row in matrix:
    #     print(row)
    # print(f"Shortest distance from {src} to {dest}: {shortest_dist}")


if __name__ == "__main__":
    main()
