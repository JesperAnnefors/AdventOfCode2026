colourNbr = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}

def getInput():
    with open("input.txt") as f:
        return f.readline()

def main():
    input = getInput()
    current = colourNbr["r"]
    distance = 0
    for char in input:
        nbr = colourNbr[char]
        if nbr <= current:
            distance += 6 - current + nbr
        elif nbr > current:
            distance += nbr - current
        current = nbr
    print(distance)

main()