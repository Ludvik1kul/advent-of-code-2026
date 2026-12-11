from collections import Counter
import time
start = time.time()
data = []
with open("7/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        i=i.split(" ")
        for r in i:
            if "X" in r:
                print(i)
        if i[2]=="between":
            data.append([i[0],i[-3],i[-1]])
            continue
        if i[2]=="at":
            cords = i[-1].split(",")
            data.append([i[0],cords[0],cords[1], 0])
            continue
        if i[-2]=="from":
            cords = i[2].split(",")
            data.append([i[0],cords[0],cords[1],i[-1]])
            continue

overview = {}
determined = {}
appears_inline = {}

def check_inline(a,b,c,ov):

    if ov.get(a) != None:
            for j in range(len(ov.get(a))):
                if b in ov[a][j] or c in ov[a][j]:
                    ov[a][j].append(b)
                    ov[a][j].append(c)
                    ov[a][j]=list(set(ov[a][j]))
    else:
        ov[a]=[[a,b,c]]
    return ov
for i in data:
    if len(i)==3:
        a = i[0]
        b = i[1]
        c = i[2]
        print(a,b,c)
        appears_inline=check_inline(a,b,c,appears_inline)
        appears_inline=check_inline(b,c,a,appears_inline)
        appears_inline=check_inline(c,a,b,appears_inline)
        if not overview.get(b):
            overview[b]=[]
        if not overview.get(c):
            overview[c]=[]

        
    if len(i)==4 and i[-1]==False:
        determined[i[0]] = (int(i[1]),int(i[2]))
        continue

    if not  overview.get(i[0]):
        overview[i[0]]=[]
    
    overview[i[0]].append([i[1],i[2]])
    if len(i)==4:
        overview[i[0]][-1].append(i[3])
        if not overview.get(i[3]):
            overview[i[3]]=[]

que = list(overview.keys())
#print(appears_inline)
determined["NH"]=(16856,20729)
determined["VHPSHM"]=(17532,20329)
determined["RDGGQ"]=(16127, 20300)
counter= 1
def inline_order():
    for i in appears_inline:
        for j in range(len(appears_inline[i])):
            if len(appears_inline[i][j])>3:
                print(i,appears_inline[i])
                for z in appears_inline[i][j]:
                    print("overview",z,overview.get(z))
                    print("determined",z,determined.get(z))
                    print("inline",z, appears_inline[z])
                input()
            if len(appears_inline[i][j])==3:
                total = [1 if determined.get(x)!=None else 0 for x in appears_inline[i][j]]
                if sum(total)==2:
                    a,b,c = appears_inline[i][j]
                    if total[0]==0:
                        x_cord = int((determined[b][0] +determined[c][0])/2)
                        y_cord = int((determined[b][1]+determined[c][1])/2)
                        determined[a] = (x_cord,y_cord)
                    if total[1]==0:
                        x_cord = int(determined[a][0] + int(determined[a][0]-determined[c][0]))
                        y_cord = int(determined[a][1] + int(determined[a][1]-determined[c][1]))
                        determined[b] = (x_cord,y_cord)
                    if total[2]==0:
                        x_cord = int(determined[a][0] + int(determined[a][0]-determined[b][0]))
                        y_cord = int(determined[a][1] + int(determined[a][1]-determined[b][1]))
                        determined[c] = (x_cord,y_cord)

#inline_order()

while que:
    counter+=1
    if counter%100000==0:
       print(len(determined))
       inline_order()
       print(len(determined))
    curr = que.pop(0)
    found = determined.get(curr)
    if found != None:
        found=True
    if found==None:
        found=False
    to_be_used=[]

    dubs = []
    for info in overview[curr]:
        if len(info)==3:
            placed = determined.get(info[2])
            if placed != None and not found:
                base_X, base_y = determined[info[2]]
                new_x = base_X+ int(info[0])
                new_y = base_y + int(info[1])
                determined[curr]=(new_x,new_y)
                
            if placed == None and found:
                base_X, base_y =determined[curr]
                new_x = base_X - int(info[0])
                new_y = base_y - int(info[1])
                determined[info[2]] = (new_x,new_y)
            
            to_be_used.append(info)
        if len(info)==2:
            a, b= info
            dubs.append(info)
            #if found and determined.get(a) != None and determined.get(b)!=None:
            #    continue
            if determined.get(a) != None and determined.get(b)!=None and not found:
                new_x = int((determined[a][0]+determined[b][0])/2)
                new_y = int((determined[a][1]+determined[b][1])/2)
                determined[curr]=(new_x,new_y)
                #continue
            if found and determined.get(a) != None and determined.get(b)==None:
                change_x = determined.get(curr)[0] -determined.get(a)[0]
                change_y = determined.get(curr)[1] - determined.get(a)[1]
                determined[b]= (determined[curr][0]-change_x, determined[curr][1]-change_y)
                #continue
            if found and determined.get(b) != None and determined.get(a)==None:
                change_x = determined.get(curr)[0] -determined.get(b)[0]
                change_y = determined.get(curr)[1] - determined.get(b)[1]
                determined[a]= (determined[curr][0]-change_x, determined[curr][1]-change_y)
                #continue
            to_be_used.append(info)

        couples= dict()
        for x,y in dubs:
            if couples.get(x)==None:
                couples[x]=[]
            couples[x].append(y)
            if couples.get(y)==None:
                couples[y]=[]
            couples[y].append(x)
        for keys in couples:
            matching= 0
            if len(couples[keys])>1:
                for units in couples[keys]:
                    if determined.get(units) != None:
                        matching=determined[units]
                if matching!= 0:
                    for units in couples[keys]:
                        determined[units]=matching

    if determined.get("X")!= None:
        break
    overview[curr]=to_be_used

    if len(to_be_used)>0:
        que.append(curr)
print(determined["X"])


    
#print(determined["GG"])
end = time.time()
print("Time taken: ", end-start)


