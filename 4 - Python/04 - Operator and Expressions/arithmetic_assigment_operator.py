'''
+=
-=
*=
/=
//=
%=
**= 
'''

a = 9
a += 2 # a = a + 2
print(a)
a -= 2
print(a)
a *= 2
print(a)
a /= 2
print(a)
a //= 2
a %= 2
print(a)

a **= 2
print(a)


a, b, c = 2, 3, 4
x = 10

x += a * b - c
print(x)


# Float
a = 10.5
b = 3.1
c = a // b
print(c)
c = a % b
print(c)


# Boolean
a = True + True
print(a)

# Resultant Data Type
a = True + True
b = True + 5
c = 3 + 2.4
d = True + 2.4
e = 3 + (2 + 3j)
f = True + 3 + 4.5 + (2 + 3j)

print(a, b, c, d, e, f, sep=", ") # 2, 6, 5.4, 3.4, (5+3j), (10.5+3j)

# in Expression bool < int < float < complex
