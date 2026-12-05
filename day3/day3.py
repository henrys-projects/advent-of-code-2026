with open("input.txt") as input:
    map = [[True if c == "#" else False for c in line] for line in input.read().splitlines()]


def get_or_none(row, col):
    if 0 <= row < len(map) and 0 <= col < len(map[row]):
        return map[row][col]
    else:
        return None


def count_straight_squares(row, col):
    top_left = map[row][col]
    if not top_left:
        return 0

    squares = 0

    for right_col in range(col + 1, len(map[row])):
        offset = right_col - col

        top_right = get_or_none(row, col + offset)
        bottom_left = get_or_none(row + offset, col)
        bottom_right = get_or_none(row + offset, col + offset)

        if top_right and bottom_left and bottom_right:
            squares += 1

    return squares


def count_rotated_squares(row, col):
    top_left = map[row][col]
    if not top_left:
        return 0

    squares = 0

    for top_right_row in range(row, len(map)):
        for right_col in range(col + 1, len(map[row])):
            row_offset = top_right_row - row
            col_offset = right_col - col

            top_right = get_or_none(row + row_offset, col + col_offset)
            bottom_left = get_or_none(row + row_offset + col_offset, col + col_offset - row_offset)
            bottom_right = get_or_none(row + col_offset, col - row_offset)

            if top_right and bottom_left and bottom_right:
                squares += 1

    return squares


straight_squares = 0
rotated_squares = 0

for row in range(len(map)):
    for col in range(len(map[row])):
        straight_squares += count_straight_squares(row, col)
        rotated_squares += count_rotated_squares(row, col)

print(f"Part 1: {straight_squares}")
print(f"Part 2: {rotated_squares}")
