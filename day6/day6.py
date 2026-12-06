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

max_id = 0
starting_corner_id = None

for source_id in id_mappings:
    max_id = max(max_id, source_id)

    if len(id_mappings[source_id]) == 2:
        starting_corner_id = source_id

path = [starting_corner_id]
placed_ids = {starting_corner_id}

while True:
    outer_ids = id_mappings[path[-1]] - placed_ids

    if len(outer_ids) == 0:
        break

    outer_id1, outer_id2 = outer_ids

    placed_ids.add(outer_id1)
    placed_ids.add(outer_id2)

    inner_id, = (id_mappings[outer_id1] & id_mappings[outer_id2]) - placed_ids

    path.append(inner_id)
    placed_ids.add(inner_id)

center_id = path[len(path) // 2]
print(f"Part 1: {center_id}")