def getInput():
    with open("input.txt") as f:
        return f.readline()

def addDistance(char, negate):
    return colorCount[char] * 6 + negate

input = getInput()
colorCount = {}
for char in input:
    colorCount[char] = colorCount.get(char, 0) + 1

distance = 0
negate = 0

if "r" in colorCount:
    distance += addDistance("r", negate)

negate = -1

if "v" in colorCount:
    distance += addDistance("v", negate)
else:
    negate -= 1

if "b" in colorCount:
    distance += addDistance("b", negate)
    negate = -1
else:
    negate -= 1

if "g" in colorCount:
    distance += addDistance("g", negate)
    negate = -1
else:
    negate -= 1

if "y" in colorCount:
    distance += addDistance("y", negate)
    negate = -1
else:
    negate -= 1

if "o" in colorCount:
    distance += addDistance("o", negate)

print(distance)