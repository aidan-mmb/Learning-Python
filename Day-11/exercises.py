# Day 11 Exercises

def add_two_numbers(a, b):
    return a+b

def area_of_circle(r):
    return 3.14*r**2

def add_all_nums(*nums):
    sum = 0
    for i in nums:
        if type(i) == 'num':
            sum += i
        else:
            return 'arguments are not all numbers'
    return sum

def convert_celsius_to_fahrenheit(c):
    return c*9/5 + 32

def check_season(month):
    if month == 'September' or month == 'October' or month == 'November':
        return 'Autumn'
    elif month == 'December' or month == 'January' or month == 'February':
        return 'Winter'
    elif month == 'March' or month == 'April' or month == 'May':
        return 'Spring'
    else:
        return 'Summer'

def calculate_slope(eq):
    return str(eq).split('x')[0]

import math
def solve_quadratic_eqn(a, b, c):
    return {(-b + math.sqrt(b**2 - 4*a*c))/(2*a), (-b - math.sqrt(b**2 - 4*a*c))/(2*a)}

def print_list(lst):
    for item in lst:
        print(item)

def reverse_list(lst):
    rev_list = []
    for item in lst:
        rev_list.insert(0, item)
    return rev_list

def add_item(lst, item):
    lst.append(item)
    return lst

def remove_item(lst, item):
    lst.remove(item)
    return lst

def sum_of_numbers(n):
    sum = 0
    for i in range(n+1):
        sum += i
    return sum

def sum_of_odds(n):
    sum = 0
    for i in range(n+1):
        if i % 2 == 1:
            sum += i
    return sum

def sum_of_even(n):
    sum = 0
    for i in range(n+1):
        if i % 2 == 0:
            sum += i
    return sum

def evens_and_odds(n):
    odd_count = 0
    even_count = 0
    for i in range(n+1):
        if i%2 == 0:
            even_count += 1
        else:
            odd_count += 1
    print('The number of odds are', odd_count)
    print('The number of evens are', even_count)

def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

def is_empty(param):
    return len(param) == 0

def calculate_mean(lst):
    total = 0
    for i in lst:
        total +=  i
    return total/len(lst)

def calculate_median(lst):
    ordered = sorted(lst)
    if len(ordered) % 2 == 1:
        return ordered[int(len(ordered)/2)]
    else:
        return (ordered[int(len(ordered)/2)] + ordered[int(len(ordered)/2) - 1])/2

def calculate_range(lst):
    return max(lst) - min(lst)

def greet(name = 'Guest'):
    print('Hello,', name + '!')

def show_args(**args):
    text = ""
    for k, v in args.items():
        text = text + ' ' + str(k) + ': ' + str(v) + ','
    else:
        text = text[0:-1]
    print('Received:' + text)

def is_prime(n):
    if n <= 1:
        return False
    else:
        for i in range(2,n):
            if n % i == 0:
                return False
        else:
            return True

def is_unique(lst):
    for item in lst:
        if lst.index(item) == len(lst) - 1:
            return True
        elif item in lst[lst.index(item) + 1:]:
            return False
    else:
        return True

def is_same_type(lst):
    typ = type(lst[0])
    for i in range(len(lst)):
        if typ != type(lst[i]):
            return False
    else:
        return True

def valid_variable(var):
    return var.isidentifier()

