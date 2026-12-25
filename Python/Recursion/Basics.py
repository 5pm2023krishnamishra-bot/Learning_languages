# When a function calls itself repeatedly it's called Recursion
def show(n):
    print(n)
    if(n>0):
        show(n-1)

show(5)

def fact(n):
    if(n==0):
        return 1
    if(n==1):
        return 1
    else:
        return fact(n-1)*n

k=fact(5)
print(k)
