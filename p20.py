votes = {
    "ali": 0,
    "sara": 0,
    "john": 0
}

valid = 0
rejected = 0

while True:
    vote = input("Enter vote (or DONE): ").lower()

    if vote == "done":
        break

    if vote in votes:
        votes[vote] += 1
        valid += 1
    else:
        rejected += 1

print("\nVote Count:")
for candidate in votes:
    print(candidate, ":", votes[candidate])

print("Valid Votes:", valid)
print("Rejected Votes:", rejected)

highest = 0

for candidate in votes:
    if votes[candidate] > highest:
        highest = votes[candidate]

if valid > 0:
    print("\nPercentages:")
    for candidate in votes:
        percent = (votes[candidate] / valid) * 100
        print(candidate, ":", percent, "%")

    print("\nWinner:")
    for candidate in votes:
        if votes[candidate] == highest:
            print(candidate)
else:
    print("No valid votes.")