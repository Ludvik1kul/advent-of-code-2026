from collections import Counter
import time
start = time.time()
data = []
with open("9/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        data.append(i)


score = 0
changes = True


data = ["...#..","......","F...F.","L..7..","......","...#.."]

def checker(x,y):
    up = (x-1,y)
    down = (x+1,y)
    left = (x,y-1)
    right = (x,y+1)
    cordinates = [up,down,left,right]
    scores = ""
    for index, cord in enumerate(cordinates):
        a,b = cord
        if 0<=a<len(data) and 0<=b<len(data[0]):
            if index==0:
                if data[a][b] in ["7","|","F"]:
                    scores+="1"
                else:
                    scores+="0"
            if index==1:
                if data[a][b] in ["J","|","L"]:
                    scores+="1"
                else:
                    scores+="0"
            if index==2:
                if data[a][b] in ["F","-","L"]:
                    scores+="1"
                else:
                    scores+="0"
            if index==3:
                if data[a][b] in ["J","-","7"]:
                    scores+="1"
                else:
                    scores+="0"

        else:
            scores +="7"
    return scores





while changes:
    changes = False
    for i in range(len(data)):
        for j in range(len(data[0])):
            curr  = data[i][j]
            if curr !=".":
                continue
            check = checker(i,j)
            if sum([int(z) for z in check]) in [2,14]:
                print(check)
                changes=True
                if (check[0] =="1" and check[2] =="1") or (check[1]=="7" and check[3]=="7"):
                    data[i] = data[i][:j]+"J"+data[i][j+1:]
                if check =="1100":
                    data[i]= data[i][:j]+"|"+data[i][j+1:]
                if check == "1001" or (check[1]=="7" and check[2]=="7"):
                    data[i]=data[i][:j]+"L"+data[i][j+1:]
                if check == "0110" or (check[0]=="7" and check[3]=="7"):
                    data[i]=data[i][:j]+"7"+data[i][j+1:]
                if check == "0101" or (check[0]=="7" and check[2]=="7"):
                    data[i]=data[i][:j]+"F"+data[i][j+1:]
                if check == "0011":
                    data[i]=data[i][:j]+"-"+data[i][j+1:]
            if sum([int(z) for z in check]) ==8:
                if check[2]=="7":
                    if check[0] in [""]

for i in data:
    print(i)

    
end = time.time()
print("Time taken: ", end-start)


