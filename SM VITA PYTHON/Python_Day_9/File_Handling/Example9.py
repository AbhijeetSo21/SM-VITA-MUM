# how to read and write a file using "r+" mode

"""

In f.seek(offset, whence):

offset -- how many bytes to move.

whence -- the reference position from where the offset is applied.

whence can be:

0 -- from the beginning of the file (default).

1 -- from the current file position.

2 -- from the end of the file.

So in:

f.seek(0, 0)


First 0 -- offset = 0 bytes

Second 0 -- from beginning of the file

 Which means the file pointer is moved to the start of the file.

"""

with open("FileDemo.java", "r+") as f:
    data = f.read()
    print(data)
    #f.seek(10,0)  # if u don't give this, new message will be appended at the end of the file
    print("enter message\n")
    str = input()
    f.write(str)
    print("lets read again")
    f.seek(0, 0)  # place the file pointer at the beginning
    data = f.read()
    print(data)

print("Done")

