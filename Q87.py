class Person:
    def __init__(self,n,a): self.name=n; self.age=a
    def greet(self): return f"Hi, I'm {self.name} and I'm {self.age}"
p=Person("Suyash",20)
print(p.greet())
