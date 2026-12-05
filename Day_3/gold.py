input = []

with open("input.txt") as f:
  for row in f:
    input.append(row.rstrip("\n"))

treeCount = 0

for x in range(len(input)):
  for i in range(len(input[x])):
    if input[x][i] == "#":
      for y in range(x, len(input)):
        for j in range(i + 1, len(input[y])):
          height = y - x
          width = j - i
          if i - height < 0 or j - height < 0 or x + width >= len(input) or y + width >= len(input):
            break
          if input[y][j] == "#":
            if input[x + width][i - height] == "#" and input[y + width][j - height] == "#":
              treeCount += 1
    
print(treeCount)