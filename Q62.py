def fact_rec(n):
    return 1 if n<=1 else n*fact_rec(n-1)
print(fact_rec(5))
