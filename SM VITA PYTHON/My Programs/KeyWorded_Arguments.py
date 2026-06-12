def myfun1(**varg):         # keyworded argument function
    print(type(varg))
    print(varg)
    for key,value in varg.items():  # .items() is a dictionary method It returns key-value pairs as tuples
        print(key,"\t",value)
        print(varg.items())

myfun1(name="Rohit",age=30)
myfun1(name="Viraat",age=34,rollno=1,address="Mumbai")