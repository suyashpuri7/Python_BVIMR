def is_arm(n): s=str(n); p=len(s); return sum(int(d)**p for d in s)==n
print([n for n in range(1,1000) if is_arm(n)])
