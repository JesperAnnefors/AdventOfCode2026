input = []

with open("input.txt") as f:
  for row in f:
    input.append(row.rstrip("\n"))

print(input)