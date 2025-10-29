import functools
def deco(f):
    @functools.wraps(f)
    def w(*a,**k): print("before"); return f(*a,**k)
    return w
@deco
def mul(a,b): return a*b
print(mul(2,3)); print(mul.__name__)
