# Day 8 Exercises

dog = dict()
dog['name'] = 'Baloo'
dog['color'] = 'black'
dog['breed'] = 'pomeranian'
dog['legs'] = 4
dog['age'] = 7

student = {
    'first_name':'John',
    'last_name':'Smith',
    'gender':'male',
    'age':18,
    'marital_status':False,
    'skills':['coding', 'math', 'reading', 'writing'],
    'country':'Canada',
    'city':'Toronto',
    'address':{
        'street':'Palm Tree Road',
        'street_number':123
    }
}
print(len(student))
print(type(student['skills']))
student['skills'].append('typing')
keys = student.keys()
values = student.values()
student_tp = student.items()
del student['marital_status']
print(student)
del student