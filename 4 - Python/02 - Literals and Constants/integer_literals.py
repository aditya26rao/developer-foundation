# Integer Literals

''''
1) Decimal (0 to 9) -> we use Base10
2) Binary (0 & 1) -> Base2
3) Octal (0 to 7) -> 8 digits -> Base8
4) Hexa Decimal (0 to 9 and A to F) -> 16 digits -> Base16
'''


decimal = 10
binary = 0b1010
octal = 0o12
hexa = 0xA
print(decimal,binary,octal,hexa)

# we can convert the decimal to binary, octal, hexa, using bin(), oct() and hex() inbuilt functions

binary_converted_decimal = bin(decimal)
octal_converted_decimal = oct(decimal)
hexa_converted_decimal = hex(decimal)
print(binary_converted_decimal)
print(octal_converted_decimal)
print(hexa_converted_decimal)


# we can use it in complex part but only in real part, not in imaginary
c1 = 0b1010 + 15j