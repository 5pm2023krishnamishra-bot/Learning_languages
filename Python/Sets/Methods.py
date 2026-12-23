collection = {1,2,"hello","Krishna"}
print(collection)
collection.add("Python") # adding new element to the set
print(collection)
collection.remove(2) # removing an element from the set
print(collection)
collection.discard(3) # removing an element from the set, if it exists
print(collection)
collection.add(3)
collection.discard(3)
print(collection)
collection.pop() # removes and returns an arbitrary element from the set
print(collection)
collection.update([4,5,6]) # adding multiple elements to the set
print(collection)
collection.clear() # removes all elements from the set
print(collection)
collection.update([1,2,3,4,5])
print(collection)
collection2 = {4,5,6,7,8}
print(collection.intersection(collection2)) # prints the intersection of two sets
print(collection.union(collection2)) # prints the union of two sets
