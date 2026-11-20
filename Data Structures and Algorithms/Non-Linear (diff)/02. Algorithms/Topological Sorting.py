from collections import deque

# -------------------------------------------------------------------------
# Kahn's Algorithm for Topological Sorting (BFS using In-degree)
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)
# -------------------------------------------------------------------------
def topoSortKahn(n, edges):
    adjList = [[] for _ in range(n)]
    inDegree = [0] * n

    # Build adjacency list and calculate in-degree for directed edges (u -> v)
    for u, v in edges:
        adjList[u].append(v)
        inDegree[v] += 1

    # Queue contains all nodes with in-degree 0
    queue = deque([i for i in range(n) if inDegree[i] == 0])
    topoOrder = []

    while queue:
        u = queue.popleft()
        topoOrder.append(u)

        # Reduce in-degree of all adjacent nodes
        for v in adjList[u]:
            inDegree[v] -= 1
            if inDegree[v] == 0:
                queue.append(v)

    # If topoOrder doesn't contain all vertices, graph has a cycle
    if len(topoOrder) != n:
        print("Cycle detected! Graph is not a DAG (Directed Acyclic Graph).")
        return None

    return topoOrder


# -------------------------------------------------------------------------
# Main Function
# -------------------------------------------------------------------------
def main():
    # Number of vertices (0 to 5)
    n = 6

    # Directed edges: [u, v] represents directed edge u -> v
    # 5 -> 2 -> 3 -> 1
    # 5 -> 0
    # 4 -> 0
    # 4 -> 1
    edges = [
        [5, 2],
        [5, 0],
        [4, 0],
        [4, 1],
        [2, 3],
        [3, 1]
    ]

    # Graph with cycle (for testing cycle detection)
    n_cycle = 3
    edges_cycle = [
        [0, 1],
        [1, 2],
        [2, 0]
    ]

    # --- Commented function calls (simply uncomment to run) ---

    # print("Topological Sort (Kahn's):", topoSortKahn(n, edges))

    # print("Testing Graph with Cycle:")
    # print("Result:", topoSortKahn(n_cycle, edges_cycle))


if __name__ == "__main__":
    main()
