def add_key(key, operation):
  if key in nbrs.keys():
    return
  nbrs[key] = [*nbrs[nbr].copy(), (operation)]

operations = []
with open("input.txt") as f:
  operations = f.read().split(" ")

nbrs = {0: []}

for i in range(3):
  temp_dict = nbrs.copy()
  for nbr, op in temp_dict.items():
    for operation in operations:
      new_key = 0
      if operation == "[*9]":
        new_key = nbr * 9
        add_key(new_key, operation)
      elif operation == "[0->3]":
        temp = ""
        for n in str(nbr):
          if n == "0":
            temp += "3"
          else:
            temp += n
        new_key = int(temp)
        add_key(new_key, operation)
      elif operation == "[/3]":
        new_key = nbr // 3
        add_key(new_key, operation)
      elif operation == "[*5]":
        new_key = nbr * 5
        add_key(new_key, operation)
      elif operation == "[5]":
        new_key = int(str(nbr) + "5")
        add_key(new_key, operation)
      elif operation == "[oct]":
        new_key = int(oct(nbr)[2:])
        add_key(new_key, operation)
      elif operation == "[1->9]":
        temp = ""
        for n in str(nbr):
          if n == "1":
            temp += "9"
          else:
            temp += n
        new_key = int(temp)
        add_key(new_key, operation)
      elif operation == "[9]":
        new_key = int(str(nbr) + "9")
        add_key(new_key, operation)
      elif operation == "[bksp]":
        temp = str(nbr)
        if nbr < 10:
          new_key = 0
        else:
          new_key = int(temp[:-1])
        add_key(new_key, operation)

sum = 0

for x in nbrs:
  sum += x

print(sum)
