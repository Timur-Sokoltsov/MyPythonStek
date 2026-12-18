# 1

def count_words(text):
    text = text.split()
    print(f'Слов: {len(text)}')


# 2

def count_vowels(text):
    total = 0
    for i in text:
        if i in 'aeiou':
            total += 1
    
    print(f'Гласных: {total}')


# 3

def reverse_text(text):
    print(f'Наоборот: {text[::-1]}')


test = input()

count_words(test)
count_vowels(test)
reverse_text(test)
