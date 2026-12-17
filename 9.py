# Информационная система «Библиотека»
# Без ООП: данные хранятся в списке словарей, все действия — функции.
# Каталог хранится в текстовом файле library.txt,
# одна строка = одна книга, поля разделены символом "|":
# id|название|автор|год|всего|выдано

FILE_NAME = "library.txt"
SEP = "|"


# ---------- Работа с файлом ----------

def load_books():
    """Читает каталог из файла. Если файла нет — возвращает пустой список."""
    books = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(SEP)
                if len(parts) != 6:
                    print(f"Строка {line_num} повреждена и пропущена.")
                    continue
                try:
                    book = {
                        "id": int(parts[0]),
                        "title": parts[1],
                        "author": parts[2],
                        "year": int(parts[3]),
                        "total": int(parts[4]),
                        "issued": int(parts[5]),
                    }
                except ValueError:
                    print(f"Строка {line_num} повреждена и пропущена.")
                    continue
                books.append(book)
    except FileNotFoundError:
        print("Файл каталога не найден, будет создан новый.")
    return books


def save_books(books):
    """Полностью перезаписывает файл каталога."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for b in books:
            fields = [str(b["id"]), b["title"], b["author"],
                      str(b["year"]), str(b["total"]), str(b["issued"])]
            f.write(SEP.join(fields) + "\n")


# ---------- Ввод данных с проверкой ----------

def input_text(prompt, default=None):
    """Ввод непустой строки без символа-разделителя.
    Если задан default, пустой ввод оставляет старое значение."""
    while True:
        s = input(prompt).strip()
        if s == "" and default is not None:
            return default
        if s == "":
            print("Значение не может быть пустым.")
        elif SEP in s:
            print(f"Символ '{SEP}' использовать нельзя.")
        else:
            return s


def input_int(prompt, min_value=None, max_value=None, default=None):
    """Ввод целого числа в заданных границах."""
    while True:
        s = input(prompt).strip()
        if s == "" and default is not None:
            return default
        try:
            n = int(s)
        except ValueError:
            print("Нужно ввести целое число.")
            continue
        if min_value is not None and n < min_value:
            print(f"Число должно быть не меньше {min_value}.")
        elif max_value is not None and n > max_value:
            print(f"Число должно быть не больше {max_value}.")
        else:
            return n


# ---------- Вспомогательные функции ----------

def free_copies(book):
    """Свободные экземпляры: всего минус выдано."""
    return book["total"] - book["issued"]


def next_id(books):
    """Новый id = максимальный существующий + 1."""
    max_id = 0
    for b in books:
        if b["id"] > max_id:
            max_id = b["id"]
    return max_id + 1


def find_by_id(books, book_id):
    for b in books:
        if b["id"] == book_id:
            return b
    return None


def ask_book(books):
    """Спрашивает id и возвращает книгу (или None)."""
    if not books:
        print("Каталог пуст.")
        return None
    book_id = input_int("Введите id книги: ", 1)
    book = find_by_id(books, book_id)
    if book is None:
        print("Книга с таким id не найдена.")
    return book


def print_table(books):
    if not books:
        print("Книг нет.")
        return
    print()
    print(f"{'id':>4} | {'Название':<30} | {'Автор':<22} | {'Год':>4} | "
          f"{'Всего':>5} | {'Выдано':>6} | {'Свободно':>8}")
    print("-" * 100)
    for b in books:
        print(f"{b['id']:>4} | {b['title'][:30]:<30} | {b['author'][:22]:<22} | "
              f"{b['year']:>4} | {b['total']:>5} | {b['issued']:>6} | "
              f"{free_copies(b):>8}")
    print()


# ---------- Пункты меню ----------

def show_all(books):
    print_table(books)


def add_book(books):
    print("\n--- Добавление книги ---")
    title = input_text("Название: ")
    author = input_text("Автор: ")
    year = input_int("Год издания: ", 0, 2100)
    total = input_int("Количество экземпляров: ", 0)
    book = {
        "id": next_id(books),
        "title": title,
        "author": author,
        "year": year,
        "total": total,
        "issued": 0,
    }
    books.append(book)
    save_books(books)
    print(f"Книга добавлена, id = {book['id']}.")


def search_books(books):
    print("\n--- Поиск ---")
    fragment = input("Введите фрагмент названия или автора: ").strip().lower()
    if fragment == "":
        print("Пустой запрос.")
        return
    found = []
    for b in books:
        if fragment in b["title"].lower() or fragment in b["author"].lower():
            found.append(b)
    print(f"Найдено: {len(found)}")
    print_table(found)


def edit_book(books):
    print("\n--- Изменение книги ---")
    book = ask_book(books)
    if book is None:
        return
    print_table([book])
    print("Нажмите Enter, чтобы оставить старое значение.")
    book["title"] = input_text(f"Название [{book['title']}]: ", book["title"])
    book["author"] = input_text(f"Автор [{book['author']}]: ", book["author"])
    book["year"] = input_int(f"Год [{book['year']}]: ", 0, 2100, book["year"])
    # Всего экземпляров не может быть меньше, чем уже выдано
    book["total"] = input_int(f"Всего экземпляров [{book['total']}]: ",
                              book["issued"], None, book["total"])
    save_books(books)
    print("Изменения сохранены.")


def delete_book(books):
    print("\n--- Удаление книги ---")
    book = ask_book(books)
    if book is None:
        return
    if book["issued"] > 0:
        print(f"Нельзя удалить: на руках {book['issued']} экз. Сначала примите возврат.")
        return
    answer = input(f"Удалить «{book['title']}»? (д/н): ").strip().lower()
    if answer in ("д", "да", "y", "yes"):
        books.remove(book)
        save_books(books)
        print("Книга удалена.")
    else:
        print("Удаление отменено.")


def issue_copies(books):
    print("\n--- Выдача экземпляров ---")
    book = ask_book(books)
    if book is None:
        return
    free = free_copies(book)
    if free == 0:
        print("Свободных экземпляров нет.")
        return
    count = input_int(f"Сколько выдать (свободно {free}): ", 1, free)
    book["issued"] += count
    save_books(books)
    print(f"Выдано {count} экз. Свободно: {free_copies(book)}.")


def return_copies(books):
    print("\n--- Приём возврата ---")
    book = ask_book(books)
    if book is None:
        return
    if book["issued"] == 0:
        print("У этой книги нет выданных экземпляров.")
        return
    count = input_int(f"Сколько вернули (выдано {book['issued']}): ", 1, book["issued"])
    book["issued"] -= count
    save_books(books)
    print(f"Принято {count} экз. Свободно: {free_copies(book)}.")


def show_stats(books):
    titles = len(books)
    total = 0
    issued = 0
    for b in books:
        total += b["total"]
        issued += b["issued"]
    print("\n--- Статистика ---")
    print(f"Наименований:      {titles}")
    print(f"Всего экземпляров: {total}")
    print(f"Выдано:            {issued}")
    print(f"Свободно:          {total - issued}")


# ---------- Главное меню ----------

def main():
    books = load_books()
    print(f"Загружено книг: {len(books)}")

    while True:
        print("\n===== БИБЛИОТЕКА =====")
        print("1. Показать все книги")
        print("2. Добавить книгу")
        print("3. Найти по фрагменту названия или автора")
        print("4. Изменить книгу")
        print("5. Удалить книгу")
        print("6. Выдать экземпляры")
        print("7. Принять возврат")
        print("8. Статистика")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            show_all(books)
        elif choice == "2":
            add_book(books)
        elif choice == "3":
            search_books(books)
        elif choice == "4":
            edit_book(books)
        elif choice == "5":
            delete_book(books)
        elif choice == "6":
            issue_copies(books)
        elif choice == "7":
            return_copies(books)
        elif choice == "8":
            show_stats(books)
        elif choice == "0":
            save_books(books)
            print("Каталог сохранён. До свидания!")
            break
        else:
            print("Нет такого пункта.")


main()
