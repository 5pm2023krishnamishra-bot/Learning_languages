dict={'a':10, 'b':20, 'c':30}
print(dict.keys())  # prints all keys
print(dict.values()) # prints all values
print(dict.items())  # prints all key-value pairs
# dict.get(key, default_value) method returns the value of the specified key. If the key does not exist, it returns the default value.
print(dict.get('a'))  # prints the value of key 'a'
print(dict.get('d', 0))  # prints the value of key 'd' if it exists, otherwise prints 0
dict.update({'d':40, 'e':50})  # adds new key-value pairs to the dictionary
print(dict)