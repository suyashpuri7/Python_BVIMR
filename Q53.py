class CountDown:
    def __init__(self,s): self.current=s
    def __iter__(self): return self
    def __next__(self):
        if self.current<=0: raise StopIteration
        v=self.current; self.current-=1; return v
for c in CountDown(3): print(c)
