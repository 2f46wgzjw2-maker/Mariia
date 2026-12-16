# Задания: цикл while
import random  # нужен для задания 10


# Задание 1
# while повторяет тело, пока условие истинно
print("Задание 1:")
i = 1
while i <= 10:
    print(i)
    i += 1  # обязательно увеличиваем, иначе цикл будет бесконечным


# Задание 2
print("Задание 2:")
total = 0
number = int(input("Введите число (0 — конец): "))
while number != 0:              # пока не ввели 0
    total += number
    number = int(input("Введите число (0 — конец): "))
print("Сумма:", total)


# Задание 3
# Отбрасываем последнюю цифру (// 10), пока число не станет 0
print("Задание 3:")
n = int(input("Введите натуральное число: "))
count = 0
while n > 0:
    n //= 10        # // — целочисленное деление: 1234 // 10 = 123
    count += 1
print("Количество цифр:", count)


# Задание 4
print("Задание 4:")
n = int(input("Введите натуральное число: "))
digit_sum = 0
while n > 0:
    digit_sum += n % 10   # % 10 — последняя цифра: 1234 % 10 = 4
    n //= 10              # убираем эту цифру
print("Сумма цифр:", digit_sum)


# Задание 5
print("Задание 5:")
n = int(input("Введите натуральное число: "))
reversed_number = 0
while n > 0:
    # сдвигаем накопленное влево (* 10) и дописываем последнюю цифру
    reversed_number = reversed_number * 10 + n % 10
    n //= 10
print("Цифры в обратном порядке:", reversed_number)


# Задание 6
print("Задание 6:")
n = int(input("Введите n: "))
power = 1                 # 2 в степени 0 = 1
while power <= n:
    print(power)
    power *= 2            # следующая степень двойки


# Задание 7
print("Задание 7:")
correct_password = "qwerty"   # правильный пароль
password = input("Введите пароль: ")
while password != correct_password:
    print("Неверный пароль, попробуйте ещё раз")
    password = input("Введите пароль: ")
print("Доступ разрешён!")


# Задание 8
# Алгоритм Евклида: заменяем большее число остатком от деления
print("Задание 8:")
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
while b != 0:
    a, b = b, a % b       # одновременное присваивание
print("НОД:", a)


# Задание 9
# Каждое число Фибоначчи — сумма двух предыдущих: 0 1 1 2 3 5 8 ...
print("Задание 9:")
n = int(input("Введите n: "))
a, b = 0, 1
while a <= n:
    print(a)
    a, b = b, a + b       # сдвигаемся на шаг вперёд


# Задание 10
print("Задание 10:")
secret = random.randint(1, 100)   # случайное число от 1 до 100
attempts = 0                      # счётчик попыток
guess = 0
while guess != secret:
    guess = int(input("Угадайте число от 1 до 100: "))
    attempts += 1
    if guess < secret:
        print("Больше")           # загаданное число больше
    elif guess > secret:
        print("Меньше")           # загаданное число меньше
print("Угадали! Количество попыток:", attempts)
