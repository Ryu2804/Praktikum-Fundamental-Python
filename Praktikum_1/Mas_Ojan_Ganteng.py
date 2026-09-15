# Easy
b,a,q,x = map(int,input().split())
if (b%2 == 1):
    if ((a>2 or q) and x<100000):
        print("Pulang aja")
    else:
        print("Aduh gantengnyaa")
else:
    if(x>=100000):
        print("Aduh gantengnyaa")
    else:
        print("Pulang aja")

# sol lain
"""
b, a, q, x = map(int, input().split())

if x >= 100000 or (b % 2 == 1 and a <= 2 and q == 0):
    print("Aduh gantengnyaa")
else:
    print("Pulang aja")
"""