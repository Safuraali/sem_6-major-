from itertools import permutations

n = int(input("Enter number of locations (including warehouse): "))

print("Enter distance matrix row by row:")
dist = []
for _ in range(n):
    dist.append(list(map(int, input().split())))

locations = list(range(1, n))  
min_cost = float('inf')
best_route = []

for perm in permutations(locations):
    cost = 0
    prev = 0  
    for city in perm:
        cost += dist[prev][city]
        prev = city
    cost += dist[prev][0]  
    
    if cost < min_cost:
        min_cost = cost
        best_route = (0,) + perm + (0,)  


print("\nShortest route:", " -> ".join(map(str, best_route)))
print("Minimum total distance:", min_cost)
