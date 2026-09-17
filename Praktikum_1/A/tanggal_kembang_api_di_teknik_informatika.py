
d, m = map(int, input().split())

if m % 3 == 2:
    if d % 3 == 2:
        print("Bayu")
    else:
        print("Afwan")
elif m in (4, 7, 10):
    if d % 3 == 1:
        print("Bayu")
    else:
        print("Afwan")
elif m in (6, 9, 12):
    if d % 3 == 0:
        print("Bayu")
    else:
        print("Afwan")
elif m == 1:
    if d in (26, 27, 28, 29, 31):
        print("Afwan")
    elif d == 30:
        print("Bayu")
    elif d % 3 == 1:
        print("Bayu")
    else:
        print("Afwan")
else:
    if d in (28, 29, 30):
        print("Afwan")
    elif d == 31:
        print("Bayu")
    elif d % 3 == 0:
        print("Bayu")
    else:
        print("Afwan")

