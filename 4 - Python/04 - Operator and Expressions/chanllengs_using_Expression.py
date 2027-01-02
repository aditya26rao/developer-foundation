# Area of Triangle

base = float(input("Enter base: "))
height = float(input("Enter height: "))
area = (base * height) / 2
print(area)

# Area of Trapezium
a = float(input("Enter a: "))
b = float(input("Enter b: "))
h = float(input("Enter h: "))
area = ((a + b) * h ) / 2
print(area)

from math import pi
# Area of Circle
r = float(input("Enter radius: "))
area = pi * r ** 2
print(f"Area of the circle: {area:.2f}")


# Conver the Km ot Miles

'''
1 mile = 1.6 km
1km = 0.6 miles

'''
km = float(input("Enter kilometres: "))
miles = 0.621371 * km

print(f"{km} km = {miles:.2f} miles")

# Displacement
'''
initial velocity(u), and final velocity(v), and accerelation
d = ( v^2 - u^2 ) / ( 2a ) 
'''
u = 4
v = 6
a = 3
d = (v**2 - u**2) /  (2*a)
print("Displacement: ",d)


# Surface area of a cubiod
l = 10
h = 5
b = 7
total_surface_area = 2 * (l * h + l * b + b * h)
print(f"Total Surface Area of Cubiod : {total_surface_area}")

# Finding Roots of Quadratic Equation
'''
ex :- ax^2 + bx + c 
quadratic is because degree is 2.
coeffcient are a,b,c

Roots of quadratic equation, when i subsititute value x and get it 0, it roots are that x value, we get two roots, x1, and x2.

formula is : we need to import math.sqrt 

b^2 - 4ac >= 0 id discriminant
'''
import math
a,b,c = 1,-5,6
x1 = (-b + math.sqrt(b**2 - 4*a*c)) / (2*a)
x2 = (-b - math.sqrt(b**2 - 4*a*c)) / (2*a)
print("Quadratic roots are: {} and {}".format(x1,x2))