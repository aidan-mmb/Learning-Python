# Day 9 Exercises

'''age = int(input('Enter your age: '))
if age >= 18:
    print('You are old enough to drive.')
else:
    print('You need', 18-age, 'more years to learn to drive')'''

'''my_age = 50
your_age = int(input('Enter your age: '))
age_gap = abs(my_age - your_age)
if my_age > your_age:
    if age_gap == 1:
        print('I am 1 year older than you')
    else:
        print('I am', age_gap, 'years older than you')
elif my_age < your_age:
    if age_gap == 1:
        print('You are 1 year older than me')
    else:
        print('You are', age_gap, 'years older than me')
else:
    print('We are the same age')'''

'''a = int(input('Enter number one: '))
b = int(input('Enter number two: '))
if a>b:
    print(a, 'is greater than', b)
elif a<b:
    print(a, 'is less than', b)
else:
    print(a, 'is equal to', b)'''

'''grade = int(input('Enter your score: '))
if grade >= 90:
    print('A')
elif grade >= 80:
    print('B')
elif grade >= 70:
    print('C')
elif grade >= 60:
    print('D')
else:
    print('F')'''

'''month = input('Enter month: ')
if month == 'September' or month == 'October' or month == 'November':
    print('Autumn')
elif month == 'December' or month == 'January' or month == 'February':
    print('Winter')
elif month == 'March' or month == 'April' or month == 'May':
    print('Spring')
else:
    print('Summer')'''

'''fruits = ['banana', 'orange', 'mango', 'lemon']
new_fruit = input('Enter fruit: ')
if new_fruit in fruits:
    print('That fruit already exists in the list')
else:
    fruits.append(new_fruit)
    print(fruits)'''

person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

if 'skills' in person:
    print(person['skills'][int(len(person['skills'])/2)])
    print('Python' in person['skills'])
    skills_list = person['skills']
    if 'React' in skills_list and 'Node' in skills_list and 'MongoDB' in skills_list:
        print('He is a fullstack developer')
    elif 'Python' in skills_list and 'Node' in skills_list and 'MongoDB' in skills_list:
        print('He is a backend developer')
    elif 'JavaScript' in skills_list and 'React' in skills_list and len(skills_list) == 2:
        print('He is a front end developer')
    else:
        print('unknown title')

if person['is_married'] and person['country'] == 'Finland':
    print('Asabeneh Yetayeh lives in Finland. He is married.')