from collections import Counter
import time
start = time.time()
data = []
with open("6/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        i=i.split("-")
        i[1] = i[1].split(",")
        data.append(i)
overview = {}
for i in data:
    curr = i[0]

    for j in i[1]:
        if curr not in overview:
            overview[curr] = []
        overview[curr].append(j)
        if j not in overview:
            overview[j] = []
        overview[j].append(curr)

shortest = None
distance = 99999

for i in overview:
    que = [(i,0)]
    seen= set()
    highest = 0
    while que:
        j,dist = que.pop(0)
        highest = max(highest,dist)
        if j in seen:
            continue
        seen.add(j)
        for k in overview[j]:
            que.append((k,dist+1))
    if highest < distance:
        shortest = i
        distance = highest

print(overview["1"])
print(overview["2"])
print(overview["3"])
end = time.time()
print("Time taken: ", end-start)


