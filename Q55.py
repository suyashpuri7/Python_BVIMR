def squares(n):
    for i in range(n): yield i*i
for q in squares(6): print(q)
