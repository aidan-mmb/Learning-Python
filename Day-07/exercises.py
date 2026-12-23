# Day 7 Exercises

# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

len(it_companies)
it_companies.add('Twitter')
it_companies.update({'NVIDIA', 'ExpressVPN', 'Shopify'})
it_companies.remove('Oracle')
# The .remove() method removes an item from a set, and produces an error if the item is not found
# The .discard() method does the same thing, except it does not produce an error if the item is not found

union = A.union(B)
intersection = A.intersection(B)
print(A.issubset(B))
print(A.isdisjoint(B))
union_2 = B.union(A)
difference = A.symmetric_difference(B)
del A
del B

length_list = len(age)
length_set = len(set(age))
# They have the same length
# String: A collection of characters
# List: A collection of items that can be modified & do not need to be unique
# Tuple: A collection of items that can not be modified & do not need to be unique
# Set: A colleciton of items that can be modified & need to be unqiue
unique_words_count = len(set('I am a teacher and I love to inspire the and teach people'.split(' ')))
print('The number of unique words in the sentence is', unique_words_count)