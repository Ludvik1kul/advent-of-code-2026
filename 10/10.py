from collections import Counter
import time
start = time.time()
data = []
mid =[]
added= 1


with open("10/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        mid.append(i)
        if len(set([k for k in i]))==1:
            added = abs(added-1)
            if added==1:
                data.append(mid)
                mid=[]

def search(places,maze):
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    que = [(places,0)]
    seen  =set(tuple(places))
    so_far =0
    while que:
        locs ,cost = que.pop(0)
        if cost>so_far:
            so_far=cost
            print(so_far)
            print("len que",len(que))
        for nx,ny in directions:
            new_locs = []
            found = True
            for j in locs:
                cx, cy = j
                if maze[cx+nx][cy+ny]=="#":
                    new_locs.append(j)
                    if maze[cx][cy]!="S":
                        found=False
                    continue
                if maze[cx+nx][cy+ny] in ["@","."]:
                    found=False
                    new_locs.append((cx+nx,cy+ny))
                    continue
                if maze[cx+nx][cy+ny]=="S":
                    new_locs.append((cx+nx,cy+ny))
            if tuple(new_locs) not in seen:

                que.append((new_locs,cost+1))
                seen.add(tuple(new_locs))
            
            if found:
                return cost+1
    

ans= 1
for maze in data:
    places=[]
    for x in range(len(maze)):
        for y in range(len(maze[x])):
            if maze[x][y]=="@":
                places.append((x,y))
    curr_score = search(places=places,maze=maze)
    for i in maze:
        print(i)
    print(curr_score)
    ans*=curr_score
print(ans)
    
end = time.time()
print("Time taken: ", end-start)


