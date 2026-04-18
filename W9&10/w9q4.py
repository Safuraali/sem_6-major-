votes = {}
n = int(input("Enter number of candidates: "))
for i in range(n):
    name = input("Enter candidate name: ")
    v = int(input("Enter votes: "))
    votes[name] = v
max_votes = max(votes.values())
min_votes = min(votes.values())
winners = [name for name, v in votes.items() if v == max_votes]
losers = [name for name, v in votes.items() if v == min_votes]
if max_votes == min_votes:
    print("All candidates have same votes:", max_votes)
    print("Candidates:", ", ".join(votes.keys()))
else:
    print("Winner(s):", ", ".join(winners), "votes:", max_votes)
    print("Fewest votes:", ", ".join(losers), "votes:", min_votes)
