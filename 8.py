# Практические задания: функция как тип, параметр и результат

# ===== Функция как тип =====

# ---------- Задание 1 ----------
def say_hi():
    print("Привет!")


# Сохраняем САМУ функцию (без скобок!) в переменную
other = say_hi
# Теперь other — второе имя той же функции, вызываем через него
other()


# ---------- Задание 2 ----------
def cube(x):
    return x ** 3  # возведение в куб


# Два имени для одной функции
first = cube
second = cube

print(first(2))   # 8
print(second(3))  # 27


# ---------- Задание 3 ----------
def get_five():
    return 5


# type(get_five)   -> тип самой функции: <class 'function'>
# type(get_five()) -> тип результата вызова: <class 'int'>
print(type(get_five))
print(type(get_five()))


# ===== Функция как параметр функции =====

# ---------- Задание 4 ----------
def hello():
    print("Здравствуйте!")


# action — это функция, которую передали как аргумент
def run(action):
    action()  # вызываем переданную функцию


run(hello)  # передаём функцию без скобок


# ---------- Задание 5 ----------
def double(n):
    return n * 2


# apply применяет функцию action к числу number
def apply(action, number):
    return action(number)


print(apply(double, 6))  # 12


# ---------- Задание 6 ----------
def add_ten(n):
    return n + 10


# transform применяет action к каждому элементу списка
def transform(values, action):
    result = []                       # пустой список для результатов
    for v in values:
        result.append(action(v))      # добавляем результат применения
    return result


print(transform([1, 2, 3], add_ten))  # [11, 12, 13]


# ===== Функция как результат функции =====

# ---------- Задание 7 ----------
def factory():
    # Внутренняя (вложенная) функция
    def message():
        print("Работает")
    return message  # возвращаем функцию, а не её результат


func = factory()  # получили функцию
func()            # вызвали её -> Работает


# ---------- Задание 8 ----------
def make_adder(value):
    # Внутренняя функция «запоминает» value (это называется замыкание)
    def adder(n):
        return n + value
    return adder


add5 = make_adder(5)   # функция, прибавляющая 5
add7 = make_adder(7)   # функция, прибавляющая 7
print(add5(10))  # 15
print(add7(10))  # 17


# ---------- Задание 9 ----------
def make_counter():
    count = 0  # переменная, которую будет менять счётчик

    def counter():
        # nonlocal позволяет изменять count из внешней функции
        nonlocal count
        count += 1
        return count

    return counter


c = make_counter()
print(c())  # 1
print(c())  # 2
print(c())  # 3
