from collections import Counter
import time
start = time.time()
data = [""]
with open("4/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        data[0] += i


#data = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

score= 0
for codes in data:

    curr = score
    for i in range(1, len(codes)+1):
        buckets = [[] for _ in range(i)]
        for j, c in enumerate(codes):
            buckets[j % i].append(c)
        holds = True
        for bucket in buckets:
            if len(Counter("".join(bucket).replace("?", ""))) > 1:
                holds = False
                break
        if holds:
            #print(codes, buckets,i)
            score += i
            break
    print(score-curr)
    
print(score)
end = time.time()
print("Time taken: ", end-start)


