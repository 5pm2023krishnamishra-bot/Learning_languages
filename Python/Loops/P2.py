# using for
# Print the elements of the following list ussing a loop:
List = [1,4,9,16,25,36,49,64,81,100]
for val in List :
    print(val)

# Search for a number x in this tuple using loop:
tup=(1,4,9,16,25,36,49,64,81,100)
target=int(input("Enter an integer to find in the Given tuple : "))
for val in tup :
    if(val==target):
        print('yes ',target,' exists in the tuple')
        break
    else:
        continue
else:
    print("target doesn't exist in tuple")