print("\n--- Vertex Cover Problem (Greedy) ---")
n = int(input("Enter number of intersections: "))
e = int(input("Enter number of corridors: "))
edges = []
print("Enter corridors (vertex1 vertex2):")
for _ in range(e):
    u, v = map(int, input().split())
    edges.append((u, v))

vertex_cover = set()
while edges:
    # Count uncovered edges per vertex
    vertex_count = {}
    for u, v in edges:
        vertex_count[u] = vertex_count.get(u, 0) + 1
        vertex_count[v] = vertex_count.get(v, 0) + 1
    # Pick vertex with maximum uncovered edges
    max_vertex = max(vertex_count, key=vertex_count.get)
    vertex_cover.add(max_vertex)
    # Remove all edges incident to max_vertex
    edges = [edge for edge in edges if max_vertex not in edge]

print("\nVertices to place guards:", vertex_cover)
print("Number of guards needed:", len(vertex_cover))
