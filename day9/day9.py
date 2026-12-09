from enum import Enum


class Connection(Enum):
    REQUIRED = 0
    PROHIBITED = 1
    UNKNOWN = 2


class Trace(Enum):
    OBSTRUCTION = (False, Connection.PROHIBITED, Connection.PROHIBITED, Connection.PROHIBITED, Connection.PROHIBITED)
    DAMAGED = (True, Connection.UNKNOWN, Connection.UNKNOWN, Connection.UNKNOWN, Connection.UNKNOWN)
    VERTICAL = (False, Connection.REQUIRED, Connection.PROHIBITED, Connection.REQUIRED, Connection.PROHIBITED)
    HORIZONTAL = (False, Connection.PROHIBITED, Connection.REQUIRED, Connection.PROHIBITED, Connection.REQUIRED)
    TOP_LEFT_CORNER = (False, Connection.PROHIBITED, Connection.REQUIRED, Connection.REQUIRED, Connection.PROHIBITED)
    TOP_RIGHT_CORNER = (False, Connection.PROHIBITED, Connection.PROHIBITED, Connection.REQUIRED, Connection.REQUIRED)
    BOTTOM_LEFT_CORNER = (False, Connection.REQUIRED, Connection.REQUIRED, Connection.PROHIBITED, Connection.PROHIBITED)
    BOTTOM_RIGHT_CORNER = (False, Connection.REQUIRED, Connection.PROHIBITED, Connection.PROHIBITED, Connection.REQUIRED)

    def __init__(self, damaged, top, right, bottom, left):
        self.damaged = damaged
        self.top = top
        self.right = right
        self.bottom = bottom
        self.left = left


traces = {
    "#": Trace.OBSTRUCTION,
    ".": Trace.DAMAGED,
    "|": Trace.VERTICAL,
    "-": Trace.HORIZONTAL,
    "F": Trace.TOP_LEFT_CORNER,
    "7": Trace.TOP_RIGHT_CORNER,
    "L": Trace.BOTTOM_LEFT_CORNER,
    "J": Trace.BOTTOM_RIGHT_CORNER
}

with open("input.txt") as file:
    lines = file.read().splitlines()

grid: list[list[Trace]] = []
damaged_coordinates: list[tuple[int, int]] = []

for line in lines:
    grid.append([])
    for character in line:
        trace = traces[character]
        grid[-1].append(trace)
        if trace == Trace.DAMAGED:
            damaged_coordinates.append((len(grid[-1]) - 1, len(grid) - 1))


def get_or_none(x, y):
    if 0 <= y < len(grid) and 0 <= x < len(grid[y]):
        return grid[y][x]
    else:
        return None


def try_repair(x, y):
    top = get_or_none(x, y - 1)
    connection_top = Connection.PROHIBITED if top is None else top.bottom

    left = get_or_none(x - 1, y)
    connection_left = Connection.PROHIBITED if left is None else left.right

    right = get_or_none(x + 1, y)
    connection_right = Connection.PROHIBITED if right is None else right.left

    bottom = get_or_none(x, y + 1)
    connection_bottom = Connection.PROHIBITED if bottom is None else bottom.top

    connections = [connection_top, connection_left, connection_right, connection_bottom]

    required = connections.count(Connection.REQUIRED)

    if required == 2:
        grid[y][x] = Trace(
            False,
            Connection.REQUIRED if connection_top is Connection.REQUIRED else Connection.PROHIBITED,
            Connection.REQUIRED if connection_right is Connection.REQUIRED else Connection.PROHIBITED,
            Connection.REQUIRED if connection_bottom is Connection.REQUIRED else Connection.PROHIBITED,
            Connection.REQUIRED if connection_left is Connection.REQUIRED else Connection.PROHIBITED
        )
        return True

    unknown = connections.count(Connection.UNKNOWN)

    if required + unknown == 2:
        grid[y][x] = Trace(
            False,
            Connection.REQUIRED if connection_top in (Connection.REQUIRED, Connection.UNKNOWN) else Connection.PROHIBITED,
            Connection.REQUIRED if connection_right in (Connection.REQUIRED, Connection.UNKNOWN) else Connection.PROHIBITED,
            Connection.REQUIRED if connection_bottom in (Connection.REQUIRED, Connection.UNKNOWN) else Connection.PROHIBITED,
            Connection.REQUIRED if connection_left in (Connection.REQUIRED, Connection.UNKNOWN) else Connection.PROHIBITED
        )
        return True

    return False


while True:
    repaired = False

    for i in reversed(range(len(damaged_coordinates))):
        (x, y) = damaged_coordinates[i]

        if try_repair(x, y):
            damaged_coordinates.pop(i)
            repaired = True

    if not repaired:
        break

base_print_times = {
    Trace.OBSTRUCTION: 0,
    Trace.DAMAGED: 0,
    Trace.VERTICAL: 2,
    Trace.HORIZONTAL: 3,
    Trace.TOP_LEFT_CORNER: 5,
    Trace.TOP_RIGHT_CORNER: 7,
    Trace.BOTTOM_LEFT_CORNER: 11,
}

print_time = 0

for y in range(len(grid)):
    for x in range(len(grid[y])):
        base_print_time = base_print_times[grid[y][x]]
        position_factor = 1 + y + 1_000 * x
        print_time += base_print_time * position_factor

print(f"Part 1: {print_time}")
