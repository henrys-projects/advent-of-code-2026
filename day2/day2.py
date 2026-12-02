with open("input.txt") as input_file:
    program = input_file.read()

color_indices = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

program_indices = [color_indices[color] for color in program]

def calculate_distance(program_indices):
    position = 0
    total_distance = 0

    for index in program_indices:
        distance = (index - position) % 6
        if distance == 0: distance = 6

        total_distance += distance
        position = index

    return total_distance

print(f"Part 1: {calculate_distance(program_indices)}")

sorted_program_indices = sorted(program_indices, key=lambda index: 6 if index == 0 else index, reverse=True)

print(f"Part 2: {calculate_distance(sorted_program_indices)}")
