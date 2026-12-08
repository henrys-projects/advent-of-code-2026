from location_instructions import AbsoluteLocationInstruction, BetweenLocationInstruction, RelativeLocationInstruction, AbsoluteLocationInstruction2, BetweenLocationInstruction2, \
    RelativeLocationInstruction2

with open("input.txt") as input_file:
    lines = input_file.read().splitlines()

instructions = {}
instructions2 = []


def parse_coordinates(text):
    spilt = text.split(",")
    return int(spilt[0]), int(spilt[1])


for line in lines:
    orig = line
    split = line.split(" ", 1)
    line = split[1]

    location_name = split[0]

    instruction = None
    instruction2 = None

    if "is at" in line:
        location = parse_coordinates(line.lstrip("is at "))
        instruction = AbsoluteLocationInstruction(location)
        instruction2 = AbsoluteLocationInstruction2(location_name, location)
    elif "is between" in line:
        line = line.lstrip("is between ")
        names = line.split(" and ")
        instruction = BetweenLocationInstruction(names[0], names[1])
        instruction2 = BetweenLocationInstruction2(location_name, names[0], names[1])
    else:
        line = line.lstrip("is ")
        split = line.split(" from ")
        offset = parse_coordinates(split[0])
        instruction = RelativeLocationInstruction(split[1], offset)
        instruction2 = RelativeLocationInstruction2(location_name, split[1], offset)

    instructions[location_name] = instruction
    instructions2.append(instruction2)

shovel_location = instructions["SHOVEL"].evaluate_location(instructions)
print(f"Part 1: {shovel_location[0]},{shovel_location[1]}")

locations = {}
while "X" not in locations:
    instruction = instructions2.pop(0)
    if not instruction.populate_locations(locations):
        instructions2.append(instruction)