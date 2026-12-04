# map size 141 x 141

lines = []

with open("day3_input.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].strip()

square_count = 0

# PART 1 SOLUTION
# for i in range(len(lines)):
#     for j in range(len(lines[0])):
#         if lines[i][j] == '#':
#             print("checking square", (i, j))
#             for k in range(j+1, len(lines[0])):
#                 if lines[i][k] == '#':
#                     print("found in same line", (i, k))
#                     if (i+k-j) < len(lines) and lines[i+k-j][j] == lines[i+k-j][k] == '#':
#                         print("checking square fr now")
#                         square_count += 1
# print(square_count)


# PART 2 SOLUTION, TOOK HINT FROM AI
seen = set()

first_pt = (0,0)
checking = False
square_count = 0
for i in range(len(lines)):
    for j in range(len(lines[0])):
        if lines[i][j] == '#':
            seen.add((i, j))


for pt1 in seen:
    for pt2 in seen:
        if pt1 == pt2: continue

        dr = pt2[0] - pt1[0] #row step
        dc = pt2[1] - pt1[1] #col step
        offset = (-dc, dr)

        pt3 = (pt1[0] + offset[0], pt1[1] + offset[1])
        pt4 = (pt2[0] + offset[0], pt2[1] + offset[1])
        if pt3 in seen and pt4 in seen:
            square_count += 1
print(square_count//4)
