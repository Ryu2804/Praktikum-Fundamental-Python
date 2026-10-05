n = int(input())

mid  = n // 2
print("-" * (n+2))
for i in range(n):
    print("|", end="")
    for j in range(n):
        if i == j and i < mid:
            print("/", end="")
        elif i + j == n - 1 and (i > mid if n % 2 == 1 else i >= mid):
            print("\\", end="")
        elif j <= i and j < mid and j < n - i - 1:
            print("|", end="")
        elif i < mid:
            print("‾", end="")
        elif (i > mid if n % 2 == 1 else i >= mid):
            print("_", end="")
        else:
            print(" ", end="")
    print("")
print("-" * (n+2))