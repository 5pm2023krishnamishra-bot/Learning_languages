# Dictionaries are used to store data values in key:value pairs.
# they are unordered, changeable and indexed.
# the keys in dictionary are unique and can be of any datatype.
# They do not allow duplicates.
dict= {"key":"Value",
      "Name":"Kishna",
      "age":19,
      "is adult":True,
      "marks":75.6,
      'subjects':["maths","science","english"],
      "topics":("python","java","c++"),
      }
print(dict)
print(type(dict))
print(dict["Name"])
dict["age"]=20 #changing the value of key age
print(dict)
dict['gender']="M"# adding new key value pair in dictionary
print(dict)
nulldict={} # empty dictionary
print(nulldict)
nulldict["key"]="value" # adding key value pair in empty dictionary
print(nulldict)
# Nested Dictionaries
dict2={"name":"Krishna",
       'subjects':{
        "maths":75,
        "science":80,
        "english":90
       }}
print(dict2)
print(dict2['subjects']['maths']) # accessing nested dictionary value