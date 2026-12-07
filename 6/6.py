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


distances =[]
for i in ["1","2","3"]:
    que = [(i,0)]
    seen= set()
    while que:
        j,dist = que.pop(0)
        if j in seen:
            continue
        if j=="2026":
            distances.append(dist)
            break
        seen.add(j)
        for k in overview[j]:
            que.append((k,dist+1))

all_options=[]
bases = [(47,30),(29,59),(56,35)]



for index, i in enumerate(distances):
    base = bases[index]
    budget = i
    x, y = base
    potential_places = []
    for j in range(budget):
        potential_places.append((x+j,y+budget-j))
        potential_places.append((x+j,y-budget+j))
        potential_places.append((x-j,y+budget-j))
        potential_places.append((x-j, y-budget+j))
    all_options.append(potential_places)

print(bases)
print(distances)
all_options = [list(set(i)) for i in all_options]
final=[]
for i in all_options[1]:
    if i in all_options[0]:
        final.append(i)
ans=[]
for j in final:
    if j in all_options[2]:
        ans.append(j)
print(ans)
checked= []

#print(overview["1"]) #47,30
#print(overview["2"])#29,59
#print(overview["3"])#56,35
end = time.time()
print("Time taken: ", end-start)


