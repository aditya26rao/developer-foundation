# Base conversation

# Built in Functions

''''
bin(int) > binary
oct(int) -> Octal
hex(int) -> Hexa
int(str) -> decimal

So they o/p is string
'''

a = bin(10)
print(a, type(a))

# Let check if this converts the bool to the Binary form
s1 = bin(True)
print(s1)

# Let check for Float, :- float cant be worked,TypeError: 'float' object cannot be interpreted as an integer
s2 = bin(1.0)
print(s2)
