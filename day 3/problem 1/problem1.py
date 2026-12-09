from pathlib import Path

input = Path(__file__).with_name('input.txt').read_text().splitlines()

total_squares = 0;

def is_row_plus_distance_in_bounds(r, distance):
    return r + distance < len(input)

def is_column_plus_distance_in_bounds(c, distance):
    return c + distance < len(input[0])

def confirm_if_it_is_square(r, c, distance):
    global total_squares
    if is_row_plus_distance_in_bounds(r, distance) and is_column_plus_distance_in_bounds(c, distance):
        if input[r + distance][c] == '#' and input[r + distance][c + distance] == '#':
            total_squares += 1

def find_next_in_same_row(r, c):
    row = input[r]
    for c2 in range(c + 1, len(row)):
        if row[c2] == '#':
            distance = c2 - c;
            confirm_if_it_is_square(r, c, distance)

for r, row in enumerate(input):
    for c, column in enumerate(row):
        if column == '#':
            find_next_in_same_row(r,c)

print(total_squares)
