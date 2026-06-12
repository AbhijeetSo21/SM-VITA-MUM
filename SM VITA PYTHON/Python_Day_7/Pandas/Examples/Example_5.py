# changing index

from pandas import *

myseries=Series([10,20,30,40,50])
print(myseries)
myseries.index=['a','b','c','d','e']
print(myseries)
print(myseries[0])
myseries[1]=65   # possible
print(myseries)
myseries.rename({'d':4.5},inplace=True)

myseries1 = myseries.rename({'d':4.5})		# Inplace True is not needed

print("after renaming")
print(myseries)
