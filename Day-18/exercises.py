# Day 18 Exercises

import re

paragraph = 'I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'
# most frequent word = 'love'

points = [-12, -4, -3, -1, 0, 4, 8]
furthest_distance = points[-1] - points[0]
print(furthest_distance)

def is_valid_variable(name):
    return re.match(r"[A-Za-z_][A-Za-z0-9_]*$", name) is not None

sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_text(txt):
    regex_pattern = r'[%|@|$|&|;|#|!]'
    x = re.sub(regex_pattern, '', txt)
    return x

print(clean_text(sentence))