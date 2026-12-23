# Day 5 Exercises

lst = []
lst2 = ['dog', 'cat', 'bird', 'horse', 'cow', 'pig', 'chicken']
len(lst2)
print(lst2[0], lst2[int(len(lst2)/2)], lst2[-1])

mixed_data_types = ['Aidan', 18, 1000, False, 'Canada']
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies)
print(len(it_companies))
print(it_companies[0], it_companies[int(len(it_companies)/2)], it_companies[-1])
it_companies[0] = 'New_Company'
it_companies.append('NVIDIA')
it_companies.insert(4, 'X')
it_companies[1] = it_companies[1].upper()
'#; '.join(it_companies)
'Apple' in it_companies

it_companies.sort()
it_companies.reverse()
print(it_companies)
print(it_companies[3:])
print(it_companies[0:-3])
print(it_companies[0:4] + it_companies[5:])

it_companies.pop(0)
it_companies.pop(-1)
it_companies.pop(int(len(it_companies)/2))
it_companies.clear()
del it_companies

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
together = front_end + back_end
together.insert(5, 'Python')
together.insert(6, 'SQL')

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
min = ages[0]
max = ages[-1]
ages.insert(0, min)
ages.insert(-1, max)
median = (ages[5] + ages[6])/2
print(ages)
average = (19*3 + 20 + 22 + 24*3 + 25*2 + 26*2)/12
range = max - min
min_to_average = abs(min - average)
max_to_avergae = abs(max - average)

countries = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
middle_country = countries[int(len(countries)/2)]
first_half = countries[0:(int(len(countries)/2)+1)]
second_half = countries[(int(len(countries)/2)+1):]
countries_2 = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
china, russia, usa, *scandic = countries_2