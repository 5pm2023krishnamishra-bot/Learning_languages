# Write a recursive function  to calculate the sum of first n natural numbers.
def sum(n):
    if(n==0):
        return 0
    else:
        return sum(n-1)+n

print(sum(5))

def Print_list(list):
    if(len(list)==0):
        return 'done'
    else:
        print(list[0])
        list.pop(0)
        Print_list(list)

list=[1,3,4,6,8,9]
Print_list(list)
