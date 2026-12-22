# Day 3 Exercises

age = 18
height = 123.45
complex = 12 - 5.3j

base = float(input('Enter base: '))
height = float(input('Enter height: '))
print('The area of the triangle is', base * height * 1/2)

a = float(input('Enter side a: '))
b = float(input('Enter side b: '))
c = float(input('Enter side c: '))
print('The perimeter of the triangle is', a+b+c)

length = float(input('Enter length: '))
width = float(input('Enter width: '))
print('The area of the rectangle is', length*width)

radius = float(input('Enter radius: '))
print('The area of the circle is', 3.14*radius**2)
print('The circumference of the circle is', 2*3.14*radius)

print('For the line y = 2x-2: ')
print('Slope = 2, x-int = (1,0), y-int = (0,-2)')

import math
print('For the points (2,2) and (6,10)')
print('Slope is', (10-2)/(6-2))
print('Euclidean distance is', math.sqrt((6-2)**2 + (10-2)**2))

print('Slope #1 is 2, Slope #2 is',(10-2)/(6-2))

x = float(input('Enter x value: '))
print('On y = x^2 + 6x + 9, x =', x, 'results in y =', x**2 + 6*x + 9)

len('python')
len('dragon')
print('python' == 'dragon')
print('on' in 'python' and 'on' in 'dragon')
print('jargon' in 'I hope this course is not full of jargon')
print(not ('on' in 'python' and 'on' in 'dragon'))
str(float(len('python')))

num = int(input("Enter an integer: "))
print("Even?:", 0 == num//2)

print(7//3 == int(2.7))
print(type('10') == type(10))
print(int(9.8) == 10)

hours = int(input("Enter hours: "))
rate = int(input('Enter rate: '))
print('Your weekly earning is', hours*rate)

years = int(input('Enter number of years you have lived: '))
print('You have lived for', years*365*24*60*60, 'seconds')

print(1, 1, 1, 1, 1)
print(2, 1, 2, 4, 8)
print(3, 1, 3, 9, 27)
print(4, 1, 4, 16, 64)
print(5, 1, 5, 25, 125)