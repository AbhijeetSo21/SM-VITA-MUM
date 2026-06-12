# A closure is a function that:
# ✅ Remembers variables from its outer (enclosing) function even after that outer
# function has finished executing

'''
A lexical environment is the surrounding scope where a function is defined,
and a closure is when the function carries that environment with it
even after the outer function is finished.
'''

def outer():
    def inner():     # it's a closure
        print("inside inner function")
    print("inside outer function")
    return inner

# outer()
var1=outer()		# outer()()
var1()


# True Closure Example
def outer(x):
    def inner():
        print("Value of x:", x)
    return inner

outer(10)()


def outer():
    num=100
    def inner():     # it's a closure
        print("inside inner function\t",num)
    num=400
    print("inside outer function")
    return inner

var1=outer()
var1()

def outer_function(x):
    def inner_function(y):
        return x + y  # inner_function has access to x
    return inner_function

closure = outer_function(10)  # x is now 10
print(closure(5))  # Output: 15
