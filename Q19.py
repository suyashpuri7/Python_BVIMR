def is_leap(y): return (y%4==0 and y%100!=0) or (y%400==0)
leaps=[y for y in range(1,2026) if is_leap(y)]
print(len(leaps))
