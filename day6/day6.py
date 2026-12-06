from math import isqrt

with open("input.txt") as input:
    lines = input.read().splitlines()

id_mappings = {}


def add_id_mapping(source_id, destination_id):
    if source_id in id_mappings:
        id_mappings[source_id].add(destination_id)
    else:
        id_mappings[source_id] = {destination_id}


for line in lines:
    parts = line.split("-")
    source_id = int(parts[0])
    destination_ids = [int(destination_id) for destination_id in parts[1].split(",")]

    for destination_id in destination_ids:
        add_id_mapping(source_id, destination_id)
        add_id_mapping(destination_id, source_id)

starting_corner_id = None
edge_ids = set()

for source_id in id_mappings:
    mapping_count = len(id_mappings[source_id])

    if mapping_count == 2:
        starting_corner_id = source_id
        edge_ids.add(source_id)
    elif mapping_count == 3:
        edge_ids.add(source_id)

grid_size = isqrt(len(id_mappings))
grid = []
placed_ids = set()

coordinates_1 = None
coordinates_2 = None
coordinates_3 = None
coordinates_2026 = None

for row in range(grid_size):
    grid.append([])

    for column in range(grid_size):
        if row == 0 and column == 0:
            candidate_id = starting_corner_id
        else:
            if column == 0:
                candidate_ids = edge_ids
            else:
                candidate_ids = id_mappings[grid[row][column - 1]]

            if row == 0:
                candidate_ids = candidate_ids & edge_ids
            else:
                candidate_ids = candidate_ids & id_mappings[grid[row - 1][column]]

            candidate_ids = candidate_ids - placed_ids
            candidate_id = next(iter(candidate_ids))

        grid[row].append(candidate_id)
        placed_ids.add(candidate_id)

        if candidate_id == 1:
            coordinates_1 = (row, column)
        elif candidate_id == 2:
            coordinates_2 = (row, column)
        elif candidate_id == 3:
            coordinates_3 = (row, column)
        elif candidate_id == 2026:
            coordinates_2026 = (row, column)

centre_id = grid[grid_size // 2][grid_size // 2]
print(f"Part 1: {centre_id}")

rotations = [
    lambda coordinates: (coordinates[0], coordinates[1]),
    lambda coordinates: (coordinates[1], grid_size - 1 - coordinates[0]),
    lambda coordinates: (grid_size - 1 - coordinates[0], grid_size - 1 - coordinates[1]),
    lambda coordinates: (grid_size - 1 - coordinates[1], coordinates[0])
]

reflections = [
    lambda coordinates: coordinates,
    lambda coordinates: (coordinates[0], grid_size - 1 - coordinates[1])
]


def transform(coordinates, rotation, reflection, translation):
    coordinates = reflection(rotation(coordinates))
    return coordinates[0] + translation[0], coordinates[1] + translation[1]


target_coordinates_1 = (47, 30)
target_coordinates_2 = (29, 59)
target_coordinates_3 = (56, 35)

target_coordinates_2026 = None

for rotation in rotations:
    for reflection in reflections:
        transformed_coordinates_1 = transform(coordinates_1, rotation, reflection, (0, 0))
        translation = (target_coordinates_1[0] - transformed_coordinates_1[0], target_coordinates_1[1] - transformed_coordinates_1[1])

        transformed_coordinates_2 = transform(coordinates_2, rotation, reflection, translation)
        transformed_coordinates_3 = transform(coordinates_3, rotation, reflection, translation)

        if transformed_coordinates_2 == target_coordinates_2 and transformed_coordinates_3 == target_coordinates_3:
            target_coordinates_2026 = transform(coordinates_2026, rotation, reflection, translation)
            break

print(f"Part 2: {target_coordinates_2026}")