# Задания: словари
# Словарь хранит пары «ключ: значение» в фигурных скобках
# Задание 1
print("Задание 1:")
grades = {"Анна": 5, "Олег": 4, "Мария": 5}
print("Оценка Олега:", grades["Олег"])   # получаем значение по ключу


# Задание 2
print("Задание 2:")
student = {"имя": "Анна", "возраст": 17, "город": "Москва"}
student["группа"] = "ПО-11"     # нового ключа нет — пара добавится
student["возраст"] = 18         # ключ есть — значение изменится
del student["город"]            # del удаляет ключ вместе со значением
print(student)


# Задание 3
print("Задание 3:")
fruits = {"яблоко": 50, "банан": 30, "груша": 70}
key = input("Введите ключ: ")
if key in fruits:               # in проверяет наличие ключа
    print(fruits[key])
else:
    print("Нет такого ключа")
# Короче то же самое: print(fruits.get(key, "Нет такого ключа"))


# Задание 4
print("Задание 4:")
data = {"a": 1, "b": 2, "c": 3}
print("Ключи:", list(data.keys()))        # keys() — все ключи
print("Значения:", list(data.values()))   # values() — все значения
print("Количество пар:", len(data))       # len() — число пар


# Задание 5
print("Задание 5:")
prices = {"хлеб": 45, "молоко": 90, "сыр": 350, "яйца": 110}
for product, price in prices.items():     # items() даёт пары (ключ, значение)
    print(f"{product}: {price} руб.")


# Задание 6

print("Задание 6:")
total = sum(prices.values())              # сумма всех цен
# Ищем самый дорогой товар вручную
most_expensive = ""
max_price = 0
for product, price in prices.items():
    if price > max_price:
        max_price = price
        most_expensive = product
print("Сумма всех цен:", total)
print("Самый дорогой товар:", most_expensive)


# Задание 7 
print("Задание 7:")
text = "hello world"
char_count = {}                           # пустой словарь
for char in text:
    if char in char_count:
        char_count[char] += 1             # символ уже был — увеличиваем
    else:
        char_count[char] = 1              # встретили впервые
print(char_count)


# Задание 8
print("Задание 8:")
sentence = "кот пёс кот мышь кот пёс"
words = sentence.split()                  # split() режет строку по пробелам
word_count = {}
for word in words:
    # get(word, 0) вернёт 0, если слова ещё нет в словаре
    word_count[word] = word_count.get(word, 0) + 1
print(word_count)
# Ищем слово с наибольшим счётчиком
most_common = ""
max_count = 0
for word, count in word_count.items():
    if count > max_count:
        max_count = count
        most_common = word
print("Самое частое слово:", most_common)

# Задание 9
print("Задание 9:")
original = {"a": 1, "b": 2, "c": 3}
swapped = {}
for key, value in original.items():
    swapped[value] = key                  # значение становится ключом
print(swapped)


# Задание 10
print("Задание 10:")
countries = ["Россия", "Франция", "Япония", "Армения"]
capitals = ["Москва", "Париж", "Токио", "Ереван"]
# zip() соединяет списки попарно, dict() делает из пар словарь
country_capital = dict(zip(countries, capitals))
country = input("Введите страну: ")
print(country_capital.get(country, "Такой страны нет в словаре"))
