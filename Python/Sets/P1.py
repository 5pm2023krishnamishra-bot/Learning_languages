# Figure out a way to store 9 & 9.0 as seprate values in a set.
s = {9, 9.0}
print(s)
s2 = {"9","9.0"}
print(s2)
s3 = {(int, 9), (float, 9.0)}
print(s3)