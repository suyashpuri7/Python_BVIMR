def gen_even(n):
    for i in range(0,n+1,2): yield i
def gen_square(nums):
    for x in nums: yield x*x
print(list(gen_square(gen_even(10))))
