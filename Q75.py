def outer():
    x="outer"
    def inner():
        nonlocal x
        x=x.upper()
        return x
    inner()
    print(x)
outer()
