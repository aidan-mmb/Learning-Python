# Day 14 Exercises

# map() consumes a function and iterable, and applies the function to each element of the iterable
# filter() consumes a function and iterable, and keeps only elements of the iterable that satisfy the function
# reduce() consumes a function and iterable, and folds the iterable with the function from left to right into a single value

# Higher order functions are functions that consumes and/or produce a function
# Closures are functions that create and return an inner function
# Decorators are functions that consume a function, create an inner function that performs tasks,
# and returns the inner function

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

'''for country in countries:
    print(country)
for name in names:
    print(name)
for number in numbers:
    print(number)'''

upper_countries = list(map(lambda c: c.upper(), countries))
#print(upper_countries)
square_numbers = list(map(lambda x: x**2, numbers))
#print(square_numbers)
upper_names = list(map(lambda name: name.upper(), names))
#print(upper_names)

no_land = list(filter(lambda c: not c.endswith('land'), countries))
#print(no_land)
no_six = list(filter(lambda c: not len(c) == 6, countries))
#print(no_six)
less_than_six = list(filter(lambda c: len(c) < 6, countries))
#print(less_than_six)
no_start_with_e = list(filter(lambda c: not c.startswith('E'), countries))
#print(no_start_with_e)

new_numbers = list(filter(lambda x: x<500, list(map(lambda x: x**3, numbers))))
#print(new_numbers)
def get_string_lists(lst):
    return list(filter(lambda item: isinstance(item, str), lst))
#print(get_string_lists([1, 'hello', 'hi', 1834, True, 'great']))
from functools import reduce
num_sum = reduce(lambda a, b: a+b, numbers)
#print(num_sum)
sentence = '{} are north European countries.'.format(reduce(lambda a, b: a + ', ' + b, countries))
print(sentence)

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from countries import countries as c_list
def categorize_countries():
    return list(filter(lambda c: c.endswith('stan'), c_list))

def get_first_ten():
    return c_list[:10]

def get_last_ten():
    return c_list[-10:]