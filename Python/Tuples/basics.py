# Tuple is a built in data type that let's us create an immutable sequence of values. Tuples are similar to lists, but they cannot be changed after they are created. Tuples are defined using parentheses () and can contain elements of different data types.
tuple = (1, 2, 3, 4, 5)
print(type(tuple)) # <class 'tuple'>
print(tuple) # (1, 2, 3, 4, 5)
print(tuple[0]) # 1
print(tuple[1:3]) # (2, 3)
# for creating a tuple with a single element, we need to add a comma after the element.
single_element_tuple = (1,)
print(type(single_element_tuple)) # <class 'tuple'>
print(single_element_tuple) # (1,)
# if we don't add a comma, it will be considered as an integer.
not_a_tuple = (1)
print(type(not_a_tuple)) # <class 'int'>