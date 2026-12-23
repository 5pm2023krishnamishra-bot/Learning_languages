# Sets are used to store multiple items in a single variable.
# Each element in a set is unique and cannot be duplicated.
collection = {1,2,"hello","Krishna"}
print(collection)
print(type(collection))
collection2 = {1,1,2,3,3,3,4,5}
print(collection2) # duplicates are removed
print(len(collection2)) # prints the length of the set
nullset = set() # empty set
print(type(nullset))