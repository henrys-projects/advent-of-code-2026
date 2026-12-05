from itertools import batched


def all_match(chunks):
    for i in range(len(chunks[0])):
        color = chunks[0][i]
        for j in range(1, len(chunks)):
            chunk = chunks[j]
            if i >= len(chunk):
                continue

            candidate_color = chunk[i]
            if candidate_color == '?':
                continue
            elif color == '?':
                color = candidate_color
            elif candidate_color != color:
                return False
    return True


def match(chunk1, chunk2):
    for i in range(min(len(chunk1), len(chunk2))):
        if chunk1[i] != '?' and chunk2[i] != '?' and chunk1[i] != chunk2[i]:
            return False
    return True


def get_instructions(barcode):
    for chunk_size in range(1, len(barcode)):
        chunks = list(batched(barcode, chunk_size))
        if all_match(chunks):
            return chunks[0]
    return barcode


with open("input.txt") as file:
    barcodes = file.read().splitlines()

total_instructions = 0

for barcode in barcodes:
    instructions = get_instructions(barcode)
    total_instructions += len(instructions)

print(f"Part 1: {total_instructions}")

big_barcode = "".join(barcodes)

total_instructions = len(get_instructions(big_barcode))

print(f"Part 2: {total_instructions}")