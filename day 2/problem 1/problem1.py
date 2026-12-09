waypointMapping = {
'r': 1,
'o': 2,
'y': 3,
'g': 4,
'b': 5,
'v': 6,
}

sample_input_1 = 'yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryryrrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrrovgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvryrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvrooryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrryyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyorrryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoyogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrggovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryygggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrgrvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovovryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvrrovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrrvyyoryrogroggoyyorryroyor'

current_start = 'r'

distance_traveled = 0

for char in sample_input_1:
    next_point_distance = 0
    if waypointMapping[current_start] >= waypointMapping[char]:
        next_point_distance = abs(6 - waypointMapping[current_start]) + waypointMapping[char]
    else:
        next_point_distance = abs(waypointMapping[char] - waypointMapping[current_start])
    distance_traveled += next_point_distance
    current_start = char

print(distance_traveled)

