from collections import Counter

data = []
with open("input.txt") as txt:
    for i in txt.readlines():
        
        i = int(i.strip("\n"))
        data.append(i)


overview = Counter(data)
res = []
for i in overview:
    res.append((overview[i], i))

res.sort(reverse=False)
res = res[:3]
print(res)
ans = 1
for i in res:
    ans *= i[1]
print(ans)
