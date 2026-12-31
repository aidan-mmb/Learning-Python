# Day 20 Exercises

import requests
url = 'https://folger-main-site-assets.s3.amazonaws.com/uploads/2022/11/romeo-and-juliet_TXT_FolgerShakespeare.txt'
response = requests.get(url)
text = response.text
words = text.split()
frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1
words_lst = []
for w, c in frequency.items():
    words_lst.append((c, w))
words_lst.sort(reverse=True)
print(words_lst[:10])

import json
from functools import reduce
from statistics import *
with open ('./Day-20/cats.json', encoding='utf-8') as f:
    cats = json.load(f)
    cat_weights = []
    for cat in cats:
        calc = []
        range = cat['weight']['metric']
        range_lst = range.split()
        for c in range_lst:
            if c.isdigit():
                calc.append(int(c))
        else:
            weight = reduce(lambda a, b: (a+b)/2, calc)
            cat_weights.append(weight)
min_weight = min(cat_weights)
max_weight = max(cat_weights)
mean_weight = mean(cat_weights)
median_weight = median(cat_weights)
mode_weight = mode(cat_weights)
stdev_weight = stdev(cat_weights)
print(cat_weights)
print('Min:', min_weight)
print('Max:', max_weight)
print('Mean:', mean_weight)
print('Median:', median_weight)
print('Mode:', mode_weight)
print('Standard Deviation:', stdev_weight)

with open ('./Day-20/cats.json', encoding='utf-8') as f:
    cats = json.load(f)
    cat_lives = []
    for cat in cats:
        calc = []
        range = cat['life_span']
        range_lst = range.split()
        for c in range_lst:
            if c.isdigit():
                calc.append(int(c))
        else:
            life = reduce(lambda a, b: (a+b)/2, calc)
            cat_lives.append(life)
min_life = min(cat_lives)
max_life = max(cat_lives)
mean_life = mean(cat_lives)
median_life = median(cat_lives)
mode_life = mode(cat_lives)
stdev_life = stdev(cat_lives)
print(cat_lives)
print('Min:', min_life)
print('Max:', max_life)
print('Mean:', mean_life)
print('Median:', median_life)
print('Mode:', mode_life)
print('Standard Deviation:', stdev_life)