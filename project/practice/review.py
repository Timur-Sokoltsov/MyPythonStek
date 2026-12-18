
# Сумма чисел от 1 до n

def sum_n(n):
    total = sum(range(1, int(n) + 1))

    return(total)


# Спрашиваем слово и отзеркаливаем его

def inverse(text):
    return text[::-1]


# 5 чисел. Находим минимальное и максимальное

def max_and_min(numbers):
    arr = []
    numbers = numbers.split()
    for i in numbers:
        arr.append(int(i))
    
    return f'max = {max(arr)} min = {min(arr)}'

print(sum_n(input('Укажите число: ')))
print(inverse(input('Введите текст: ')))
print(max_and_min(input('Укажите 5 чисел через пробел: ')))