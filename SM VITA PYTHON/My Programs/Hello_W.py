x = 5
print("Even") if x % 2 == 0 else print("Odd")

for i in range(2):
    for j in range(2):
        print(i, j)

a = b = c = 100
print(a)
print(b)
print(c)

x, y, z = "ABC"
print(x)
print(y)
print(z)

d = dict(a=1, b=2, c=3)
# print(d.get("a"))
# # print(d.get(1))           None
# print(d)
# print(type(d))
#
# del d["a"]
# d.pop("b")
# print(d.pop("b"))      2     pop() returns removed value.
# print(d)
# # d.popitem()           Removes last inserted pair.
# # d.clear()               Removes all elements.
for key in d:
    print(d[key])           # print(key)        prints key
for k, v in d.items():
    print(k, v)

# result = {}
# for i in range(5):
#     result[i] = i*i
# print(result)
result = {i:i*i for i in range(5)}
print(result)

# d = {1:"A", 1:"B"}
# print(d)
# Output {1:'B'}
# Explanation:
# Duplicate keys overwrite previous values.


# d = {"a":1}
# d["a"] += 1
# print(d)

print(''.join(['a','b','c']))       # List to String  join() works only with strings.
s = "a b c"
print(s.split())       # String to List

# print(dir(list))      String methods list
try:
    1/0
except Exception as e:
    print(type(e))
    print(e)
import numpy as np
a = np.array([[1],[2],[3]])
b = np.array([10,20,30])
print(a)
print(a + b)



