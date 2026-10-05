s = input()
s = s.lower()
alphabet =['a','b','c','d','e'
           ,'f','g','h','i','j',
           'k', 'l', 'm' ,'n' ,'o'
           ,'p','q','r','s','t',
           'u','v','w','x','y','z']
dic  = {} 
for i in s:
    if i not in alphabet: 
        continue
    if i in dic:
        dic[i] +=1
    else:
        dic[i] = 1
for i in sorted(dic):
    print(i,":",dic[i])