# Literals

a = 10
b = 5
c = a + b

d = input("Enter Name")

# The Direct value which are used in the programs are called Literals, as above of examples a and b are literals. and are also called as constants

# We have diff types of Literals

# 1) Int Literals
a = 201
b = 135246198 # its not readable, we use _ from end to start after leaving 3

b = 135_246_198
# c = 358_ # we cant use this
# d = _125 # we cant use this

print(b)

# 2) Float Literals
a = 9.75
b = 15.0
c = 12E2
d = 12.5e-2 #(0.125)
e = 12_5.67
f = 12_5.6_7
 
 ### Note :- underscore should only between the value, not at the begining or ending
 
# 3) bool Literals same as bool

# 4) Complex Literals
a = 4 + 5j
b = 1_2 + 1_4j
c = 1.4 + 2.5j
# d = 1._4 + 2._5j  # we cnat use this

print(a,b,c,)

# 5) String Literals -. we can ',", ''' quotes
first_name = "Aditya"
last_name = 'Rao'
name = '''Aditya Rao'''

print(first_name)
print(last_name)
print(name)
