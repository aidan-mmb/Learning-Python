# Day 4 Exercises

string1 = ['Thirty', 'Days', 'Of', 'Python']
print(' '.join(string1))
string2 = ['Coding', 'For', 'All']
company = ' '.join(string2)
print(company)
company_length = (len(company))
company_upper = company.upper()
company_lower = company.lower()

company_caps = company.capitalize()
company_title = company.title()
company_title = company.swapcase()
company_slice = company[7:]
print((company.find('Coding')) >= 0)
print(company.replace('Coding', 'Python'))
print('Python for Everyone'.replace('Everyone', 'All'))
print(company.split(' '))

print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(', '))
print(company[0])
print(company[-1])
print(company[10])

acronym_1 = 'PFE'
acronym_2 = 'CFA'
print(company.index('C'))
print(company.index('F'))
print('Coding For All People'.rfind('l'))
phrase = 'You cannot end a sentence with because because because is a conjuction'
phrase.index('because')
phrase.rindex('because')
phrase.replace('because', '')
phrase.index('because')

print(company.startswith('Coding'))
print(company.endswith('coding'))
print('   Coding For All      '.strip(' '))
'30DaysOfPython'.isidentifier()
'thirty_days_of_python'.isidentifier()
list = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(list))

print('I am enjoying this challenge\nI just wonder what is next')
print('Name\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\tHelsinski')

radius = 10
area = 3.14 * radius ** 2
print('The area of a circle with radius {} is {} meters squared'.format(radius, area))

a = 8
b = 6
print('{} + {} = {}'.format(a, b, a+b))
print('{} - {} = {}'.format(a, b, a-b))
print('{} * {} = {}'.format(a, b, a*b))
print('{} / {} = {:.2f}'.format(a, b, a/b))
print('{} % {} = {}'.format(a, b, a%b))
print('{} // {} = {}'.format(a, b, a//b))
print('{} ** {} = {}'.format(a, b, a**b))