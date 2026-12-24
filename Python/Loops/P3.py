# Using for and range()
# Print numbers from 1 to 100.
for i in range (1,101,1):
    print(i)

# Print numbers from 100 to 1.
for i in range(1,101,1):
    print(101-i)

# Print the multiplication of number n.
n=int(input("enter the number : "))
for i in range(1,11):
    print(i,'*',n,'=',i*n)

# WAP to find the sum of first n numbers.(using while)
n=int(input("Enter a integer : "))
i=0
sum=0
while i<n:
    i+=1
    sum+=i
print(sum)

# WAP to find the factorial of first n numbers.(using for)
n=int(input("Enter a integer : "))
fact=1
for i in range(1,n+1,1):
    fact=fact*i
print(fact)