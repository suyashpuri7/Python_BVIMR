n=5
# 1 Right triangle
for i in range(1,n+1): print("*"*i)
print()
# 2 Inverted triangle
for i in range(n,0,-1): print("*"*i)
print()
# 3 Square
for i in range(n): print("* "*n)
print()
# 4 Right-aligned triangle
for i in range(1,n+1): print(" "*(n-i)+"*"*i)
print()
# 5 Pyramid
for i in range(1,n+1): print(" "*(n-i)+"*"*(2*i-1))
print()
# 6 Number pyramid
for i in range(1,n+1): print(" ".join(str(j) for j in range(1,i+1)))
print()
# 7 Inverted right-aligned triangle
for i in range(n,0,-1): print(" "*(n-i)+"*"*i)
print()
# 8 Diamond
for i in range(1,n+1): print(" "*(n-i)+"*"*(2*i-1))
for i in range(n-1,0,-1): print(" "*(n-i)+"*"*(2*i-1))
print()
# 9 Hollow square
for i in range(n):
    if i==0 or i==n-1: print("* "*n)
    else: print("* "+"  "*(n-2)+"* ")
print()
# 10 Hollow pyramid
for i in range(1,n+1):
    if i==n: print("* "*(2*i-1))
    else: print(" "*(n-i)+"* "+"  "*(i-2)+("* " if i>1 else ""))
print()
# 11 Floyd's triangle
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end=" ")
        num+=1
    print()
print()
# 12 Pascal's triangle
for i in range(n):
    print(" "*(n-i), end="")
    val=1
    for j in range(i+1):
        print(val, end=" ")
        val = val*(i-j)//(j+1)
    print()
