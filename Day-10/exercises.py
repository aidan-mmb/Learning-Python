# Day 10 Exercises

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

'''for i in range(11):
    print(i)'''

'''i = 0
while i <= 10:
    print(i)
    i += 1'''

'''for i in range(10, -1, -1):
    print(i)'''

'''i = 10
while i >= 0:
    print(i)
    i -= 1'''

"""text = '#'
for i in range(7):
    print(text)
    text = text + '#'"""

'''text_2 = '# # # # # # # #'
for i in range(8):
    print(text_2)'''

'''for i in range(11):
    print(i, 'x', i, '=', i**2)'''

'''for item in ['Python', 'Numpy','Pandas','Django', 'Flask']:
    print(item)'''

'''for i in range(0, 101, 2):
    print(i)'''

'''for i in range(1, 101, 2):
    print(i)'''

'''x = 0
for i in range(101):
    x += i
else:
    print('The sum of all number is', x)'''

'''x_odd, x_even = 0, 0
for i in range(101):
    if i % 2 == 0:
        x_even += i
    else:
        x_odd += i
else:
    print('The sum of all evens is ' + str(x_even) + '. And the sum of all odds is ' + str(x_odd) + '.')'''

'''from countries import countries
land_countries = []
for country in countries:
    if country.endswith('land'):
        land_countries.append(country)
else:
    print(land_countries)'''

'''fruits = ['banana', 'orange', 'mango', 'lemon']
fruits_rev = []
for fruit in fruits:
    fruits_rev.insert(0, fruit)
else:
    print(fruits_rev)'''

from countries_data import countries_data
languages_st = set()
for country in countries_data:
    languages_st.update(country['languages'])
else:
    print('Total Number Of Languages: ', len(languages_st))