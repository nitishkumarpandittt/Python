v = 6 # number of vertices/nodes
e = 7 # number of edges

edges = [(0,1), (0,3), (0,4), (1,2), (1,5), (2,4), (3,4)]
print(v, e, edges)

# adjacency list -> 2d list (size = v)
adjList = []

for i in range(v):
    adjList.append([])

for edge in edges:
    x = edge[0]
    y = edge[1]

    adjList[x].append(y)
    adjList[y].append(x)

for i in range(v):
    print(i, "->", adjList[i])

# adjacency matrix -> v*v matrix
adjMatrix = []

for i in range(v):
    adjMatrix.append([-1]*v)

for edge in edges:
    x = edge[0]
    y = edge[1]

    adjMatrix[x][y] = 1
    adjMatrix[y][x] = 1

# print(adjMatrix)
for i in adjMatrix:
    print(i)

# breadth first search
from collections import deque

q = deque([])
visited = [False]*v
ans = []

q.append(0)
visited[0] = True
ans.append(0)

while q:
    front = q.popleft()
    for x in adjList[front]:
        if not visited[x]:
            q.append(x)
            visited[x] = True
            ans.append(x)

print(ans)

# depth first search -> append after pop
s = []
visited = [False]*v
ans = []

s.append(0)
visited[0] = True

while s:
    top = s.pop()
    ans.append(top)
    for x in adjList[top]:
        if not visited[x]:
            s.append(x)
            visited[x] = True

print(ans)
