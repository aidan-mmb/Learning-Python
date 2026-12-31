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

#print(most_spoken_languages('./Day-19/countries_data.json', 10))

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

#print(most_populated_countries('./Day-19/countries_data.json', 10))

def emails():
    with open('./Day-19/email_exchanges_big.txt', encoding='utf-8') as f:
        lines = f.read().splitlines()
        lines = [line for line in lines if '@' in line and not 'nakamura' in line and not '-' in line]
        emails = []
        for line in lines:
            line_lst = line.split(' ')
            for text in line_lst:
                if '@' in text:
                    emails.append(text)
        emails = list(set(emails))
        emails.sort()
        return emails
                
#print(emails())

def find_most_common_words(file, count):
    with open(file, encoding='utf-8') as f:
        word_counts = {}
        lines = f.read().splitlines()
        for line in lines:
            row = line.split()
            for word in row:
                word_counts[word] = word_counts.get(word, 0) + 1
        word_counts_2 = []
        for w, c in word_counts.items():
            word_counts_2.append((c, w))
        word_counts_2.sort(reverse=True)
        return word_counts_2[slice(0, count)]

print(find_most_common_words('./Day-19/obama_speech.txt', 10))
print(find_most_common_words('./Day-19/michelle_obama_speech.txt', 10))
print(find_most_common_words('./Day-19/donald_speech.txt', 10))
print(find_most_common_words('./Day-19/melina_trump_speech.txt', 10))
print(find_most_common_words('./Day-19/romeo_and_juliet.txt', 10))

import csv

with open('./Day-19/hacker_news.csv') as f:
    csv_reader = csv.reader(f, delimiter=',')
    p_count = 0
    for row in csv_reader:
        for text in row:
            if 'python' in text or 'Python' in text:
                p_count += 1
                break
    print(p_count)

with open('./Day-19/hacker_news.csv') as f:
    csv_reader = csv.reader(f, delimiter=',')
    j_count = 0
    for row in csv_reader:
        for text in row:
            if 'JavaScript' in text or 'javascript' in text or 'Javascript' in text:
                j_count += 1
                break
    print(j_count)

with open('./Day-19/hacker_news.csv') as f:
    csv_reader = csv.reader(f, delimiter=',')
    j_count_2 = 0
    for row in csv_reader:
        valid = False
        for text in row:
            if 'JavaScript' in text:
                valid = False
                break
            elif 'Java' in text:
                valid = True
        else:
            if valid:
                j_count_2 += 1
    print(j_count_2)