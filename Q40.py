try:
    x=int("5")
except ValueError:
    print("error")
else:
    print("x=",x)
finally:
    print("cleanup")
