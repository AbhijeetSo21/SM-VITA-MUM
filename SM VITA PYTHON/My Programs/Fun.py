1.

def add():
	print("In add")

def modify():
	print("In modify")

def delete():
	print("In delete")

num = int(input("Enter a number: "))

match num:
	case 1:
		add()
	case 2:
		modify()
	case 3:
		delete()

2.

def square(num):
	return num**2

num = int(input("Enter a number: "))
print(square(num))

3.

def disp(*var):
	print(var)

ch = input("Enter a character: ")
num = int(input("Enter a number: "))
st = input("Enter a string: ")

disp(ch, num, st)


4.

def myfun1():
	print('In myfun1')

def myfun2():
	myfun1()

myfun2()

5.

def check_number(num):
		if num > 0:
			return 1
		elif num < 0:
			return -1
		else:
			return 0

num = int(input("Enter a number: "))
print(check_number(num))


6.

def toggle_char(ch):
    if ch.islower():
        return ch.upper()
    elif ch.isupper():
        return ch.lower()
    else:
        return ch

print(toggle_char('A'))
print(toggle_char('a'))
print(toggle_char('1'))


7.

def toog(st):
	if st.isupper():
		return st.swapcase()
	elif st.islower():
		return st.swapcase()
	else:
		return st


st = input("enter your name : ")
print(toog(st))


8.


9.


def fun(*var):
	return(sum(var))

print(fun(1, 2, 3, 8, 9))







