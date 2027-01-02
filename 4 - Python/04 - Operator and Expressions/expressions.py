# Expressions

''''
What are expressions ?
Precendece of Operators ?
Associativity of Operators ?
importanace of parenthesis ?
'''

# Expressions are writing using operand and operator

x = 3 + 4 * 5; print(x)

# Precendence of Operators

"""
(), **, *,/,%, and + and - 
*,/,% cames under same, and + and - also cames under same precendence

we can also say as BODMAS Rule

2	**	Exponentiation
3	+x, -x	Unary plus and minus
4	*, /, //, %	Multiplication, division, floor division, modulus
5	+, -	Addition and subtraction

"""

x = 5 + 2 * 3 - 8 / 2

# Associativity :- if we have same precedence, we use associaitivy based on LR or RL

x = 2 ** 3 ** 2
# so here in expression, it associaitivy is RL, so we need to go from Right to Left, so here frist 3 ** 2 -> 9, then 2 ** 9 :- 512
print(x)

# Parenthesis

x = (5 + 2) * (6 - 4) / 2

print(x)


# Program to Find Area of Rectangle

# Area of Rectangle is length * breadth

length = 15
breadth = 5
area = length * breadth
print(f"Area of Rectangle: {area}")
