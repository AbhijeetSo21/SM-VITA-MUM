def call(fun):
    fun()
    print('Inside Caller function')


def show1():
    print('In 1')
def show2():
    print('In 2')
def show3():
    print('In 3')

call(show1)
call(show2)
call(show3)


def outer():
    def inner():
        print('Inner')
    print('Outer')
    return inner

var1 = outer()
var1()


