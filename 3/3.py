from collections import Counter
import time
start = time.time()
data = []
with open("26/3/input.txt") as txt:
    for i in txt.readlines():
        i = i.strip("\n")
        data.append(i)


squares = 0
#data = ["#.###", ".##.#", "##.##",".#.#.",".##.#"]



#data = ["#..#..#", ".......", ".......", "#..#..#", ".......", ".......","#..#..#"]

covered = set()

for line in range(len(data)):
    #print(line)
    for i in range(len(data[line])):
        if data[line][i] == "#":

            for j in range(1,max(len(data)-line, len(data[line])-i)):
                #print(line, i, j)

                #a = (line,i)
                #b = ( line+j, i)
                #c  = (line+j,i+j)
                #d = (line, i+j)   
                for k in range(0,j):
                    #b_ = (line+j-k, i+k)
                    #c_ = (line+j-2*k, i+j)
                    #d_ = (line-k, i+j-k)
                    if 0<= line-k < len(data) and 0<= line+j-k < len(data) and 0<=i+j < len(data[line]) and 0<= i+j-k < len(data[line]) : 
                        if data[line+j-k][i+k] == data[line+j-2*k][i+j] == data[line-k][i+j-k] == "#":
                            squares += 1
print(squares)
end = time.time()
print("Time taken: ", end-start)


