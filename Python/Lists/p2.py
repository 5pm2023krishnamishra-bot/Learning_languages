# WAP to check if a list contains a pallindrome of elements.
list=[]
check=True
count=int((input("enter the number of elements in list : ")))
for i in range (0,count,1):
    enter=input("enter the element : ")
    list.append(enter)
j=int(count/2)    
for i in range(0,j,1):
    if(list[i]==list[count-1-i]):
        check=True
        continue
    else:
        check=False
        break
if(check==True):
    print("Yes Pallindrome")
else:
    print("Not a Pallindrome")    
