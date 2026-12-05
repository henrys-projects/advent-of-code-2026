import math
from collections import Counter

with open("input.txt") as input_file:
    input_lines = input_file.read().splitlines()

ids = [int(line) for line in input_lines]

id_counts = Counter(ids)
id_counts = [id_count[0] for id_count in id_counts.most_common()]

print(f"Part 1: {math.prod(id_counts[:3])}")
print(f"Part 2: {math.prod(id_counts[-3:])}")