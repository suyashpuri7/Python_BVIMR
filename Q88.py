class Calc:
    def add(self,a,b,c=None):
        return a+b if c is None else a+b+c
class Base:
    def say(self): return "Base"
class Child(Base):
    def say(self): return "Child"
print(Calc().add(1,2), Calc().add(1,2,3))
print(Base().say(), Child().say())
