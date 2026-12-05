input = []

with open("input.txt") as f:
  for row in f:
    input.append(row.rstrip("\n"))

treeCount = 0

for x in range(len(input)):
  for i in range(len(input[x])):
    if input[x][i] == "#":
      for j in range(i + 1, len(input[x])):
        if input[x][j] == "#":
          side = j - i
          if x + side < len(input) and input[x + side][i] == "#" and input[x + side][j] == "#":
            treeCount += 1

print(treeCount)
