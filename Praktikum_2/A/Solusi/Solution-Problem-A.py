s = input().strip().lower()

dic  = {} 
for i in s:
    if i in dic:
        dic[i] +=1
    else:
        dic[i] = 1
for i in sorted(dic):
    print(i,":",dic[i])