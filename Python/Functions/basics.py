# Functions are block of statements that perform a specific task
# def func_name(param1,param2..):
#    return vol

# func_name(arg1,arg2..)  #function call
def cal_sum(a,b):
    sum=0
    sum=a+b
    return sum

def avg_3no(a,b,c):
    avg=(a+b+c)/3
    return avg

a=int(input("enter the  first integer :"))
b=int(input("enter the  second integer :"))
c=int(input("enter the  third integer :"))
print('sum of first two int =',cal_sum(a,b))
print("avg of first three integers =",avg_3no(a,b,c))

# Built in functions
# 1- print()
# 2- len()
# 3-type()
# 4-range()

# Default Parameters
def prod_2(a=1,b=1):
    return a*b

print(prod_2())
print(prod_2(a,c))