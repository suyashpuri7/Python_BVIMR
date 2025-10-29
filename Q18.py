def is_prime(n):
    if n<=1: return False
    if n<=3: return True
    if n%2==0: return False
    i=3
    while i*i<=n:
        if n%i==0: return False
        i+=2
    return True
def is_perfect(n):
    if n<=1: return False
    s=1; i=2
    while i*i<=n:
        if n%i==0:
            s+=i
            if i!=n//i: s+=n//i
        i+=1
    return s==n
def is_arm(n):
    s=str(n); p=len(s)
    return sum(int(d)**p for d in s)==n
a,b=1,200
primes=[n for n in range(a,b+1) if is_prime(n)]
perfects=[n for n in range(a,b+1) if is_perfect(n)]
arms=[n for n in range(a,b+1) if is_arm(n)]
print("primes", primes)
print("perfects", perfects)
print("armstrongs", arms)
