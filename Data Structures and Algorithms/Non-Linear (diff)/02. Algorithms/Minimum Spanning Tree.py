from heapq import heappop, heappush

# -------------------------------------------------------------------------
# Disjoint Set Union (DSU) / Union-Find with Path Compression & Union by Rank
# Time Complexity: O(alpha(V)) per operation (~ O(1))
# Space Complexity: O(V)
# -------------------------------------------------------------------------
class DSU:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return False  # Already in the same component (cycle detected)

        # Union by rank
        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1

        return True


# -------------------------------------------------------------------------
# 1. Kruskal's Algorithm (Greedy algorithm using DSU)
# Time Complexity: O(E log E) or O(E log V)
# Space Complexity: O(V + E)
# -------------------------------------------------------------------------
def kruskal(n, edges):
    # Sort edges based on weight
    sorted_edges = sorted(edges, key=lambda x: x[2])
    dsu = DSU(n)

    mst_weight = 0
    mst_edges = []

    for u, v, wt in sorted_edges:
        if dsu.union(u, v):
            mst_weight += wt
            mst_edges.append([u, v, wt])
            if len(mst_edges) == n - 1:
                break

    return mst_weight, mst_edges


# -------------------------------------------------------------------------
# 2. Prim's Algorithm (Greedy algorithm using Min-Heap)
# Time Complexity: O((V + E) log V)
# Space Complexity: O(V + E)
# -------------------------------------------------------------------------
def prims(n, edges, start=0):
    adjList = [[] for _ in range(n)]

    for u, v, wt in edges:
        adjList[u].append([v, wt])
        adjList[v].append([u, wt])

    visited = [False] * n
    heap = [(0, start, -1)]  # (weight, current_node, parent_node)

    mst_weight = 0
    mst_edges = []

    while heap and len(mst_edges) < n:
        wt, u, p = heappop(heap)

        if visited[u]:
            continue

        visited[u] = True
        mst_weight += wt

        if p != -1:
            mst_edges.append([p, u, wt])

        for v, w in adjList[u]:
            if not visited[v]:
                heappush(heap, (w, v, u))

    return mst_weight, mst_edges


# -------------------------------------------------------------------------
# Main Function
# -------------------------------------------------------------------------
def main():
    # Number of vertices (0 to 4)
    n = 5

    # Input graph: [u, v, weight]
    edges = [
        [0, 1, 2],
        [0, 3, 6],
        [1, 2, 3],
        [1, 3, 8],
        [1, 4, 5],
        [2, 4, 7],
        [3, 4, 9]
    ]

    # --- Commented function calls (simply uncomment to run) ---

    # mst_weight, mst_edges = kruskal(n, edges)
    # print("Kruskal's MST Total Weight:", mst_weight)
    # print("Kruskal's MST Edges:", mst_edges)

    # mst_weight, mst_edges = prims(n, edges, start=0)
    # print("Prim's MST Total Weight:", mst_weight)
    # print("Prim's MST Edges:", mst_edges)


if __name__ == "__main__":
    main()
