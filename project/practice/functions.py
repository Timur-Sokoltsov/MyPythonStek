def is_even(n):
    return True if n % 2 == 0 else False

print(is_even(4))  # True
print(is_even(5))  # False


def sum_list(numbers):
    total = 0
    for i in numbers:
        total += i
    return total

print(sum_list([1, 2, 3]))  # 6


def count_vowels(text):
    total = 0
    for i in text:
        if i in 'aeiou':
            total += 1
    
    return total

print(count_vowels("hello"))  # 2


def make_greeting(name, punctuation='!'):
    return f'Привет, {name}{punctuation}'

print(make_greeting("Тимур"))        # Привет, Тимур!
print(make_greeting("Тимур", "?"))   # Привет, Тимур?


# Проверка

print(is_even(4))
print(is_even(5))
print(is_even(10))

print(sum_list([1, 2, 3]))
print(sum_list([10, 20]))
print(sum_list([]))

print(count_vowels("hello"))
print(count_vowels("python"))
print(count_vowels(""))