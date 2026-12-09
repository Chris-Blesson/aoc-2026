from pathlib import Path

input = Path(__file__).with_name('input.txt').read_text().splitlines()

total_points = 0

def find_other_point(r, c, x, y):
    return r + x, c + y

def within_bounds(r, c):
    return r >= 0 and r < len(input) and c >= 0 and c < len(input[0])



def rotate_90_degrees(r, c):
    return c, -r

def find_dr_dc(r, c, r2, c2):
    dr = r2 - r
    dc = c2 - c
    return dr, dc

def find_point_b(r, c):
    for r2 in range(r, len(input)):
        for c2 in range(c, len(input[0])):
            if input[r2][c2] == '#' and c2 > c:
                global total_points
                dr, dc = find_dr_dc(r, c, r2, c2)
                x,y = rotate_90_degrees(dr, dc)
                cx, cy = find_other_point(r,c,x,y)
                dx, dy = find_other_point(r2,c2,x,y)
                
                if within_bounds(cx, cy) and within_bounds(dx, dy) and input[cx][cy] == '#' and input[dx][dy] == '#':
                    total_points += 1


for r, row in enumerate(input):
    for c, column in enumerate(row):
        if column == '#':
            find_point_b(r,c)

print(total_points)