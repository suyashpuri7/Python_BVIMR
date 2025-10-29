def repeat(n):
    def dec(f):
        def w(*a,**k):
            for _ in range(n): f(*a,**k)
        return w
    return dec
@repeat(2)
def p(m): print(m)
p("hello")
