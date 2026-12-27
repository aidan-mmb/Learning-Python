# Day 13 Exercises

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_and_zero = [i for i in numbers if i <= 0]
#print(negative_and_zero)

list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [n for x in list_of_lists for n in x]
#print(flattened)

tups = [(i, i**0, i, i**2, i**3, i**4, i**5,) for i in range(11)]
#print(tups)

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
new_countries = [[pair[0].upper(), pair[0][0:3].upper(), pair[1].upper()] for lst in countries for pair in lst]
#print(new_countries)

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
new_names = [pair[0] + ' ' + pair[1] for lst in names for pair in lst]
#print(new_names)

slope_solver = lambda eq: 'm = ' + eq.split('x')[0]
y_int_solver = lambda eq: 'y-int is (0, ' + eq.split('x')[1] + ')'

print(slope_solver('12.3x+19'))
print(y_int_solver('12.3x+19'))