def calculate_tax(income):
    tax=0
    slabs=[(250000,0),(250000,0.05),(500000,0.10),(1000000,0.20),(1000000,0.30),(float('inf'),0.40)]
    rem=income
    for width,rate in slabs:
        taxable=min(width,max(0,rem))
        tax+=taxable*rate
        rem-=taxable
        if rem<=0: break
    return tax
print(calculate_tax(3500000))
