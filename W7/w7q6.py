packet_ids = list(map(int, input("Enter packet IDs separated by space: ").split()))

even_ids = []
odd_ids = []

for pid in packet_ids:
    if pid % 2 == 0:
        even_ids.append(pid)
    else:
        odd_ids.append(pid)

print("Low Priority (Even IDs):", even_ids)
print("High Priority (Odd IDs):", odd_ids)
