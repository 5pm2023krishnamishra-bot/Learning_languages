# WAP to enter marks of n subjects from the user and store them in a dictionary .Start with an empty distionary & add one by one. Use subject name as key & marks as value.
marks ={}
n=int(input("Enter the number of sujects : "))
for i in range(n):
    subject=input("Enter the name of subject : ")
    mark=int(input("Enter the marks of subject : "))
    marks[subject]=mark
print(marks)