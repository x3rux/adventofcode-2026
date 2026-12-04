from collections import Counter
# very bad solutionaaaaaaaaaa
#part 1
# need current tracker
# order r o y g b v, start at r

pos = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
program = "bvbbobyyvvrbbbyvoyrvoyrybrvyrrryrbyyyvbbyvyvyyvbvvrvyyyyvrvyyvvvyoobyovyyyrvoyorbrbvvoobbbrvbbroovvovrrorbyryybbvorbbbyrryrrybvrvrvyrrvyrvbbrrobvrybovvvrrvyrybbroyrvrvovyvbororrbrybvyyvvvoybbvvybrbvvvryyrvrvbrvbybobyroyovroovyvrvbyvbobryvoybvvvoobbbrvbovyobvobyvvvybyrvvbrrbbvyryobboybrovvrvyvvybbvrrvyyvrbvyyvvyvbovobbyyyvyvvbbybrvvyrrbbbbyyyvbbbyvyobybvvvrybrbvbvvyvyobybbvooovvrbvrbrrbvvoborroorvybyvvvvvryvovovoyvbvbyvobrvvyoyvbrrbvvryyybybybvvrbrbvyoyvovrbyvyrrbybyorvybbovyrybvybrvbobvryooyrbbobrybovvvbbvvvbrrrvyvyrrvrrrrryvryvbbrrvbrbrrobrvyybvbovbrbvvrybybbvvbvbbybvoyovrvrvvbrovbrvyovobvvroboyyvyvvyvooboyyryvyvoyvyvobvoorvbybyovvybbyvyryvyvvvrbbvvrryrvyrbvybvbvyvoobvvrvvvyyorovbyvrvrvorovbrrovbyvvrryvyovrovoyyrryyyvoyrvybbvroyyyvvybyvbvovooyvvyybooovvobyoyvyobyovrrbvbbybrbvyybvrvbovvvvvbrvvvvvbrbvvorvvbbbvvboryvvvbvvybovyvbvyrbryyvrvrvryobvbvororvvvrovyyrvybobbvrrobbyrvbbvoyyrbyyrvvryvroybr"

def getdistance(current, next):
    if pos[next] <= pos[current]:
        return (pos[next] - pos[current]) + 6
    else:
        return pos[next] - pos[current]

current = 'r'
distance = 0
for p in program:
    distance += getdistance(current, p)
    current = p
# print(distance)

# part 2
# r o y g b v
#
test = "roygbvroygbvroygbv"
count = Counter(program)
n = len(count)
print(count)
current = 'r'
distance = 0
letters = ['r', 'o', 'y', 'g', 'b', 'v']
while count[current] != 0:
    count[current] -= 1
    distance += 6
    if count[current] == 0:
        next = current
        max_distance = 0
        for letter in letters:
            if letter not in count or count[letter] == 0: continue
            if getdistance(current, letter) > max_distance:
                max_distance = getdistance(current, letter)
                next = letter
        distance += getdistance(current, next)
        current = next
    print(count, distance)
print(distance - n*6)
