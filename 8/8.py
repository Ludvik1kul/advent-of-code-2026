from collections import Counter
import time
import math
start = time.time()
seed = "qwdbpkgr"
start=1614+100000000000000
pass_length = 16

password = seed
counter=1
pos=0
final= start+pass_length
def reverse_triangle(number):
    return  (math.sqrt(8*number+1) -1)/2
def triangle(number):
    return (number*(number+1)/2)
last = math.ceil(reverse_triangle(final))
print("last",last)


length_of_last= 1
total= 8
while total<final:
    total+=length_of_last
    length_of_last+=1

k = length_of_last-1
print("total length of password",total)
print("length_of_last_added",length_of_last)

while len(password)<2*k-1:
    to_add = password[pos:pos+counter]
    password= password+to_add[::-1]
    counter+=1
    pos+=1

size = len(password)
print("length password", len(password))

#find how much extra
while size<final:
    size+=counter
    counter+=1

print("is correct?", total-size)
print("difference in final and word", )

ending= password[k-2:2*k-3][::-1]+password[k-1:2*k-1][::-1]
starting_point = total-k-k+1
starting_point = start-starting_point
ending=ending[starting_point-1:starting_point+15]
print(ending)
print(len(ending))
seen = ["bpwdkpbqrgkpwdqr","rgkpwdqrgkbpgkpb","gkpwdqrgkbpgkpbq","qrgkpwdqrgkbpgkp","wrgkbpwdqrggdbpw"]
if ending in seen:
    print("seen")

end = time.time()
print("Time taken: ", end-start)


