def is_armstrong(n):
    s=str(n); p=len(s)
    return sum(int(d)**p for d in s)==n
print(is_armstrong(153), is_armstrong(123))
