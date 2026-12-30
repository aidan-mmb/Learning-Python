# Day 19 Exercises

with open('./Day-19/obama_speech.txt') as f:
    text = f.read()
    line_count = len(text.splitlines())
    print('Line Count:', line_count)
    word_count = len(text.split(' '))
    print('Word Count:', word_count)

import json

def most_spoken_languages(filename, count):
    with open(filename, encoding='utf-8') as f:
        countries = json.load(f)
        country_dct = {}
        for country in countries:
            for language in country['languages']:
                country_dct[language] = country_dct.get(language, 0) + 1

        pairs = []
        for l, c in country_dct.items():
            pairs.append((c, l))
        pairs.sort(reverse=True)
        return pairs[slice(0, count)]

print(most_spoken_languages('./Day-19/countries_data.json', 10))

def most_populated_countries(filename, count):
    with open(filename, encoding='utf-8') as f:
        countries = json.load(f)
        c_lst = []
        for country in countries:
            c_lst.append((country['population'], country['name']))

        c_lst.sort(reverse=True)

        c_lst_2 = []
        for p, n in c_lst:
            dct = {}
            dct['name'] = n
            dct['population'] = p
            c_lst_2.append(dct)

        return c_lst_2[slice(0, count)]

print(most_populated_countries('./Day-19/countries_data.json', 10))