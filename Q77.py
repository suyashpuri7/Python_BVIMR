def deco(f):
    def w(*a,**k):
        print("before"); r=f(*a,**k); print("after"); return r
    return w
@deco
def hi(): print("hi")
hi()
