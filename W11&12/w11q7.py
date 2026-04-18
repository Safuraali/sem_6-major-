import heapq
graph = {}
n = int(input("Enter number of nodes: "))
for i in range(n):
    node = input("Enter node name: ")
    graph[node] = {}

    m = int(input("Enter number of neighbors of " + node + ": "))

    for j in range(m):
        neighbor = input("Enter neighbor: ")
        weight = int(input("Enter distance: "))
        graph[node][neighbor] = weight

start = input("Enter starting node: ")
distances = {node: float('inf') for node in graph}
distances[start] = 0
pq = [(0, start)]
while pq:
    current_distance, current_node = heapq.heappop(pq)
    for neighbor, weight in graph[current_node].items():
        distance = current_distance + weight

        if distance < distances[neighbor]:
            distances[neighbor] = distance
            heapq.heappush(pq, (distance, neighbor))
print("Shortest distances:", distances)
