""" randint() function generates new set of random numbers everytime. If we want to fix the generation of random numbers,
we should use "seed()" function by passing any number as an argument. """


"""
Seed does not decide the first number; it initializes the internal state of the random generator, which then produces a fixed sequence.

Seed is not the number you get, it is the starting point that controls which numbers you get.

"""

from numpy import *

random.seed(15)    # this can be any number  , try commenting this

first=random.randint(1,100,12)
print(first)     # no matter how many times we execute the code, it will display same set of numbers
print("size of the array is\t",first.size)

