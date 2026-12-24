# WAF to print the length of a list.
def print_list_len(list):
    print(len(list))

# WAF to print the elements of a list in a single line.(list is the parameter)
def print_list(list):
    print(list)

# WAF to find the factorial of n.
def fact(n):
    fact=1
    for i in range(1,n+1,1):
        fact*=i
    return fact

# WAF to covert USD to INR
def USD_INR(rs):
    val=rs*97
    return val

list=[1,3,4,5,9]
n=5
print_list_len(list)
print_list(list)
print("factorial of 5=",fact(n))
print("1USD =",USD_INR(1),'rs.')