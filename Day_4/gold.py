input = ""

with open("input.txt") as f:
  for row in f:
    input += row.rstrip("\n")

result = []
i = 0
while i < len(input):
  result = list(input[:i + 1])
  j = 0
  while j < len(input):
    result_idx = j % len(result)
    if input[j] == result[result_idx] or input[j] == "?":
      pass
    elif result[result_idx] == "?":
      result[result_idx] = input[j]
    else:
      break
    j += 1
  if j == (len(input)):
    break
  i += 1
print(len(result))