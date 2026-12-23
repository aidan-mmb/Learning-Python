# Day 6 Exercises

empty_tuple = ()
brothers = ('bob', 'joe', 'jimmy')
sisters = ('mary', 'suzie')
siblings = brothers + sisters
print('I have', len(siblings), 'siblings')
family_members = ('Mom', 'Dad') + siblings

mother, father, *siblings = family_members
fruits = ('strawberries', 'blueberries', 'grapes', 'bananas')
vegetables = ('carrots', 'cauliflower', 'peppers')
animal_products = ('beef', 'eggs', 'chicken')
food_stuff_tp = fruits + vegetables + animal_products
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt[0:4] + food_stuff_lt[6:])
print(food_stuff_lt[3:-3])
del food_stuff_tp
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)