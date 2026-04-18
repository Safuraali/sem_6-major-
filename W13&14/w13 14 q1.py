def find(parent, u):
    if parent[u] != u:
        parent[u] = find(parent, parent[u])
    return parent[u]

def union(parent, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)
    if root_u != root_v:
        parent[root_v] = root_u
        return True
    return False

def sort_edges(edges):
    n = len(edges)
    for i in range(n):
        for j in range(i+1, n):
            if edges[i][2] > edges[j][2]:
                edges[i], edges[j] = edges[j], edges[i]
    return edges

def kruskal(n, edges):
    edges = sort_edges(edges)  # sort edges by weight
    parent = list(range(n))     # init parent array
    mst = []
    total_cost = 0

    for u, v, w in edges:
        if union(parent, u, v):
            mst.append((u, v, w))
            total_cost += w

    return mst, total_cost


n = int(input("Enter number of islands: "))
e = int(input("Enter number of connections: "))

edges = []
for _ in range(e):
    u, v, w = map(int, input("Enter island1 island2 cost: ").split())
    edges.append((u, v, w))

mst, cost = kruskal(n, edges)


print("\nConnections in MST:")
for u, v, w in mst:
    print(f"{u} - {v} : {w}")

print("Minimum Total Cable Length:", cost)
