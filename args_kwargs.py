# №1 sum_all

def sum_all(*numbers):
    total = sum(numbers)

    return total

print(sum_all(1, 2, 3))       # 6
print(sum_all(10))            # 10
print(sum_all(1, 2, 3, 4, 5)) # 15


# №2 join_words

def join_words(*words):
    end = ' '.join(words)
    
    return end

print(join_words("hello", "world"))  # hello world
print(join_words("я", "учу", "python"))  # я учу python


# №3 print_user

def print_user(**data):
    pass