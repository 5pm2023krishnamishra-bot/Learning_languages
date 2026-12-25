f=open('sample.txt','r')
# 'r' = open for reading  (default)
# 'w' = open for writing, truncating the file first
# 'x' = create a new file and open it for writing
# 'a' = open for writing , appending to the end of file if it exists
# 'b' = binary mode
# 't' = text mode (default)
# '+' = open a disk fiile for the updating (reading and writing)
data=f.read()
print(data)
print(type(data))
f.close()

f=open("sample.txt",'r')
data=f.read(7)#reads first seven letters of a file.
line1=f.readline()#reads one line at a time.
print(data)
print(line1)
f.close()

# Writing to a file
f=open('sample.txt','w')
f.write("I want to learn JavaScript tomorrow" "\nHello , how are you")
f.close()
