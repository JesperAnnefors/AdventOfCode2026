input = []

with open("input.txt") as f:
  for row in f:
    input.append(row.rstrip("\n"))

result_sum = 0
for row in input:
  i = 0
  while i < len(row):
    result = list(row[:i + 1])
    j = 0
    while j < len(row):
      result_idx = j % len(result)
      if row[j] == result[result_idx] or row[j] == "?":
        pass
      elif result[result_idx] == "?":
        result[result_idx] = row[j]
      else:
        break
      j += 1
    if j == (len(row)):
      result_sum += len(result)
      break
    i += 1
print(result_sum)
