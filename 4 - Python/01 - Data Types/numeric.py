# Numeric
'''
1) int
2) float
3) bool
4) complex

'''

# Numeric Type

# 1) int -> supports both + and - value. and data size has no limit.
"""
x = 100, 
x is decalartion of variable, and 100 is initialization to the variable


# Memory size of the int
x = 101 , # this size is 28 byte

we can cehck the size using the getsizeof() by importing the sys
"""

import sys

print(sys.getsizeof(101))
print(sys.getsizeof(125646898978979))


"""
**Integers are immutable in Python.** When we assign a new value to an integer variable, a new integer object reference Id is created. The original object is not modified; it remains unchanged.
"""

x = 101
print(f'id {id(x)}')

x = 205
print(f'id {id(x)}')


# 2) float -> we can declare float value with decimal, it allwos both + and - values

'''
1) floating point representation

a = 1250
1250 -> 125 X 100 -> 125 X 10^2 -> 125 X E2 -> 125 E 2 , so 125 is mantissa and 2 is exponent


b = 23.45
23.45 -> 2345 / 100 -> 2345 / 10^2 -> 2345 X E -2 -> 2345 E -2
this is the floating point representation
'''

a = 29.75
b = -1.75
c = -2.5E2
d = -3.1E-2
print(a)
print(b)  # - 1.75
print(c) # -250.0
print(d)  # -0.031


# 3) bool -> True or False
x = True
y = False

''''
bool is integral value also, True is 1 and False is 0
bool are used in conditions or logic
'''

# 4) Complex -> Real + Imaginary ( a + bj ) or ( a + bJ )
'''
in Mathematical terms,  j = - of root 1
ex:- 5 + Root of -9
     5 + rot of -1 * root of -9
     5 + j * 3
     5 + j3
'''
c1 = 5 + 9j
c2 = 2.5 + 1.5j
c3 = complex(4,6) # complex(real, imginary)

# we can cehck the type of the data types using type()

print(type(c3))
print(c3)