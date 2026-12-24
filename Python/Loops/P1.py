# Numbers from 1 to 100
count =0
while count<100:
    count+=1
    print(count)

# Numbers from 100 to 1
count=100
while count>0:
    print(count)
    count-=1

# Multiplication table of 'n'
n=int(input("enter a integer"))
i=0
while i<10:
    i+=1
    print(n,'*',i,"=",n*i)

# Printing elements of a list
List = [1,4,16,25,36,49,64,81,100]
j=0
while j<len(List):
    print(List[j])
    j+=1

# Search for a number in a Tuple using While Loop
Tup=(1,4,9,16,25,36,49,64,81,100)
target=int(input("Enter the integer to find in the Tuple : "))
k=0
while k<len(Tup):
    if(target==Tup[k]):
        print(target," exists in tuple at index =",k)
        break
    else:
        k+=1
if(k==len(Tup)):
    print("target doesn't exist in the tuple")    