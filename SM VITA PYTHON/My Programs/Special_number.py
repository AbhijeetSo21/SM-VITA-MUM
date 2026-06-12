import math

num = int(input("Enter a number: "))
temp = num

sum_fact = 0

while temp > 0:
    digit = temp%10
    sum_fact += math.factorial(digit)
    temp //= 10
if sum_fact == num:
    print('Special Number', sum_fact)
else:
    print('Not a Special number')
