from math import sqrt, ceil

with open("input.txt") as file:
    lines = file.read().splitlines()

seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])


def find_password():
    password = ""

    for i in range(start, start + length):
        while i >= len(seed):
            n = ceil((-1 + sqrt(1 + 8 * (i - len(seed)))) / 2)
            extended_length = len(seed) + (n * (n + 1)) // 2

            distance_from_right = extended_length - i

            i = n + distance_from_right
        password += seed[i - 1]

    return password


print(f"Part 1: {find_password()}")

start = start + 100_000_000_000_000

print(f"Part 2: {find_password()}")
