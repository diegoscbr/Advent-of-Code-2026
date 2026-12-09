
frequencyMap = {}
with open("inputs/day1.txt", "r") as file:
    for line in file:
        line.rstrip("\n")
        line=int(line)
        if line not in frequencyMap:
            frequencyMap[line] = 1
        elif line in frequencyMap:
            frequencyMap[line] += 1


sortedTopVals = sorted(frequencyMap.values(), reverse=True)
top3 = sortedTopVals[0:3]
res = []
for item in list(frequencyMap.items()):
    if item[1] in top3:
        res.append(item[0])

result = 1
for r in res:
    result *= r
print(result)

sortedBottomVals = sorted(frequencyMap.values())
bottom3 = sortedBottomVals[0:3]
res = []
for item in list(frequencyMap.items()):
    if item[1] in bottom3:
        res.append(item[0])
result = 1
for r in res:
    result *= r
print(result)
