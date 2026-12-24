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
