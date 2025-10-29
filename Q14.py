def is_leap(y):
    return (y%4==0 and y%100!=0) or (y%400==0)
print(is_leap(2024), is_leap(1900))
