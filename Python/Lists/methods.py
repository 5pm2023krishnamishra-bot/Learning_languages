list=[1,2,3]
list.append(4) #adds an element at the end.
print(list)
list.sort() #sorts in ascending order.
print(list)
list.sort(reverse=True) #sorts list in descending order 
print(list)
list.reverse()#reverses the list
print(list)
# list.insert(idx,el) insert element at index
list.insert(1,5) 
print(list)
list.remove(5) #removes the first occurrence of the element
print(list)
# list.pop(idx) removes the element at idx
list.pop(1)
print(list)