# Type Conversation
# built in funcitons
'''
int()
float()
str()
bool()
complex()
'''

##### Int() #####

a = "53"
x = int(a)
print(x,type(x))

a = True
x = int(a)
print(x,type(x))


# a = "Alexa"
# x = int(a)
# print(x,type(x))


a = 5.3
x = int(a)
print(x,type(x))

# We can convert the binary literal to Int also, usually we write 0b1010 as normal directly without using the qoutes, but we are using inbuilt type func, so we need to specify them as valid string, as we have b,o or x in integer literals

s1 = "0b1010"
s2 = int(s1,2)
print(s2,type(s2))


###-------------- float() -------------###

i = 125
b = True
s = "12.75"

x = float(i)
print(x,type(x))

y = float(b)
print(y, type(y))

z = float(s)
print(z,type(z))


###-------------- bool() -------------###
# it always gets True for anything, only give False when it 0, None, Empty

a = 10
b = -12
c = -12E-3
d = 3+4j
e = "False"
f = 0
x = ""

s1 = bool(a)
print(s1,type(s1))

s2 = bool(b)
print(s2,type(s2))

s3 = bool(c)
print(s3,type(s3))

s4 = bool(d)
print(s4,type(s4))

s5 = bool(e)
print(s5,type(s5))

s6 = bool(f)
print(s6, type(s6))

s7 = bool(x)
print(s7, type(s7))


###-------------- complex() -------------###
a = 10
b = -12.4
c = True
d = False
e = 3+4j

s1 = complex(a)
print(s1, type(s1))
s2 = complex(b)
print(s2, type(s2))
s3 = complex(c)
print(s3, type(s3))
s4 = complex(d)
print(s4, type(s4))
s5 = complex(e)
print(s5, type(s5))


###-------------- str() -------------###
# str() converts anythign into a string

a = 10
b = -12.4
c = True
d = False
e = 3+4j

s1 = str(a)
print(s1, type(s1))
s2 = str(b)
print(s2, type(s2))
s3 = str(c)
print(s3, type(s3))
s4 = str(d)
print(s4, type(s4))
s5 = str(e)
print(s5, type(s5))
