nums = [1,2,3,4,5]
veggies = ['potato','brinjal','Ladyfinger','cucumber']
for val in nums :
    print(val)

for val in veggies:
    print(val)

# range()
# range functions returns a sequence of numbers, starting from 0 by  default, and increase by 1 (by default), and stops before a specified number.
# range(start,stop,step)
for el in range(5):
    print(el)
for el in range(1,5):
    print(el)
for el in range (1,5,2):
    print(el)

# pass statement 
# pass is a null statement that does nothing. It is used as a placeholder for future code.
for i in range(5):
    pass