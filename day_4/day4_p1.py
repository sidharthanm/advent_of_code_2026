import re

with open(r"C:\Users\raghu\Downloads\advent_of_code_2026\advent_of_code_2026-main\day_4\input_day_4.txt","r") as f :
    inp = []
    for i in f:
        a = i.replace("?",".")
        inp.append(a.strip())


minlen= [2000]
word =  "roygbv"
def rec(cur,ind,val,minlen):
    if cur in visited:
        return 

    if len(cur)> minlen[0]:
        return
    regob = [cur[i%len(cur)] for i in range(len(val))]
    regob = ''.join(regob)
    # print(cur)
    # if cur =="v":
    #     print(cur,ind,val,minlen)
    
    if ind==len(word):

        return
    if re.match(val,regob):
        minlen[0] = min(minlen[0],len(cur))        
        # print(minlen)
        return True
    
    if len(cur)>=len(val):
       return False
    # print(cur)
    visited.add(cur)
    for i in range(len(word)):
        rec(cur+word[i],ind,val,minlen)

res = 0
for i in inp:
    # print(i)
    minlen[0]= 5000
    # print(i)
    visited = set()
    for j in word: 
        rec(f"{j}",0,i,minlen)
    res += minlen[0]
# print(re.match("(v...v)+","(v)+"))
# print(re.match("(v)+","v..a..v"))
print(res)



