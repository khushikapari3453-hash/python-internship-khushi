data = {
    "A": 1,
    "B": 2,
    "C": 3
}

invert = {}

for key, value in data.items():
    invert[value] = key

print(invert)