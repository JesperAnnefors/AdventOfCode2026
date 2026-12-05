input = []

with open("input.txt") as f:
  for row in f:
    input.append(row.rstrip("\n"))

counts = {}

for row in input:
  counts[row] = counts.get(row, 0) + 1

sorted = {k: v for k, v in sorted(counts.items(), key=lambda item: -item[1])}

biggest = list(sorted.items())[:3]

product = 1

for row in biggest:
  product *= int(row[0])

print(product)