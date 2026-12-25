# Day 12 Exercises

import random
'''id = ''
for i in range(6):
    new = str(random.randint(0,9))
    id = id + new
else:
    print(id)'''

def user_id_gen_by_user():
    char_count = int(input('Enter number of characters: '))
    id_count = int(input('Enter number of IDs: '))
    for i in range(id_count):
        id = ''
        for i in range(char_count):
            new = str(random.randint(0,9))
            id = id + new
        else:
            print(id)

def rgb_color_gen():
    r = str(random.randint(0, 255))
    g = str(random.randint(0, 255))
    b = str(random.randint(0, 255))
    return 'rgb(' + r + ',' + g + ',' + b + ')'

def list_of_hexa_colors(count):
    lst =  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 'a', 'b', 'c', 'd', 'e', 'f']
    hex_array = []
    for x in range(count):
        hex = '#'
        for i in range(6):
            num = random.randint(0, 15)
            choice = str(lst[num])
            hex = hex + choice
        else:
            hex_array.append(hex)
    else:
        return hex_array

def list_of_rgb_colors(count):
    rgb_array = []
    for i in range(count):
        rgb = rgb_color_gen()
        rgb_array.append(rgb)
    else:
        return rgb_array

def generate_colors(gen, count):
    if gen == 'hexa':
        array = list_of_hexa_colors(count)
    if gen == 'rgb':
        array = list_of_rgb_colors(count)
    print(array)

def random_seven():
    array = []
    for i in range(7):
        while i == len(array):
            num = random.randint(0, 9)
            if not num in array:
                array.append(num)
    else:
        return array