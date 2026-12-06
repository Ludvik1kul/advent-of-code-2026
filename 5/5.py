from collections import Counter
import time
start = time.time()
data = [""]
with open("5/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        i=i.split()
        data= i

different_scores =[set(),set(),set(),set()]
different_scores[0].add("0")
different_scores[1].add("0")
different_scores[2].add("0")
different_scores[3].add("0")

print(data)
seen = set()
que = ["0"]
while que:
    print(len(seen))
    j = que.pop(0)
    if j in seen:
        continue
    seen.add(j)
        
    for o in range(len(data)):
        if data[o] == "[bksp]":
            if j != "0":

                curr = (j[:-1])
                if 5>len(curr) > 0:
                    que.append(curr)
        elif data[o] == "[9]":
            
            curr = str(int(j+"9"))
            if 5>len(curr) > 0:
                que.append(curr)
        elif data[o] == "[2]":
            curr = str(int(j+"2"))
            if 5>len(curr) > 0:
                que.append(curr)
        elif data[o] == "[*5]":
            curr = str(int(j)*5)
            if 5>len(curr) > 0:
                que.append(curr)
        elif data[o] == "[oct]":
            curr = str(oct(int(j)))[2:]
            if 5>len(curr) > 0:
                que.append(curr)
        elif data[o] == "[1->9]":
            curr = str(int(j.replace("1","9")))
            if 5>len(curr) > 0:
                que.append(curr)
        elif data[o] == "[0->3]":
            print("0->3")
            curr = str(int(j.replace("0","3")))
            if 5>len(curr) > 0:
                que.append(curr)
        elif data[o] == "[*9]":
            print("*9")
            curr = str(int(j)*9)
            if 5>len(curr) > 0:
                que.append(curr)
        elif data[o] == "[/2]":
            print("/2")
            curr = str(int(j)//2)
            if 5>len(curr) > 0:
                que.append(curr)

total = [int(i) for i in seen]
print(sum(total))



end = time.time()
print("Time taken: ", end-start)


