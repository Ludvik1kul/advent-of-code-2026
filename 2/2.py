from collections import Counter

data = ""
with open("2/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        data = i

print(data)
roygbv = "roygbv"
overview = dict()
for o in range(len(roygbv)):
    overview[roygbv[o]] = o

counts = Counter(data)
score =0

curr = "r"
print(counts)
score += counts["r"]*6 
score += counts["v"]*6 -1
score += counts["b"]*6 -1
score += counts["y"]*6 -2
score += counts["o"]*6 -1
print(len(data)*6 - 5)
print(score)




