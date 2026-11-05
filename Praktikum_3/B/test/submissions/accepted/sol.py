tokens = input().split()

stack = []
for tok in tokens:
    if tok == ")":
        kanan = stack.pop()
        op = stack.pop()
        kiri = stack.pop()
        stack.pop()  # buang "("
        stack.append("(" + op + " " + kiri + " " + kanan + ")")
    else:
        stack.append(tok)

print(stack[0])
