# create simple module file and import it
with open("mymodule.py","w") as f:
    f.write('def hello(n):\n    return "Hello "+n')
import importlib
m=importlib.import_module("mymodule")
print(m.hello("Suyash"))
