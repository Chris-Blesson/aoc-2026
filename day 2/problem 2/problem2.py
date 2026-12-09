waypointMapping = {
'r': 1,
'o': 2,
'y': 3,
'g': 4,
'b': 5,
'v': 6,
}

order = ['r', 'v', 'b', 'g', 'y', 'o']

actual_input = 'yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryryrrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrrovgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvryrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvrooryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrryyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyorrryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoyogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrggovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryygggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrgrvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovovryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvrrovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrrvyyoryrogroggoyyorryroyor'

sample_input = "roygbvroygbvroygbv"

occurrences = {'r': 0, 'v': 0, 'b': 0, 'g': 0, 'y': 0, 'o': 0};

for char in actual_input:
    occurrences[char] += 1

rearranged_input = ''; 
for i in range(len(order)): rearranged_input += order[i] * occurrences[order[i]]

print(rearranged_input)

current_start = 'r'

distance_traveled = 0

for char in rearranged_input:
    next_point_distance = 0
    if waypointMapping[current_start] >= waypointMapping[char]:
        next_point_distance = abs(6 - waypointMapping[current_start]) + waypointMapping[char]
    else:
        next_point_distance = abs(waypointMapping[char] - waypointMapping[current_start])
    distance_traveled += next_point_distance
    current_start = char

print(distance_traveled)

