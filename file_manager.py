import os
import shutil

def create_file(name):
    open(name, 'w').close()
    print("Файл создан")

def delete_file(name):
    if os.path.exists(name):
        os.remove(name)
        print("Файл удален")
    else:
        print("Файл не найден")

def rename_file(old, new):
    os.rename(old, new)
    print("Файл переименован")

def copy_file(src, dst):
    shutil.copy(src, dst)
    print("Файл скопирован")

def move_file(src, dst):
    shutil.move(src, dst)
    print("Файл перемещен")

def create_folder(name):
    os.mkdir(name)
    print("Каталог создан")

def delete_folder(name):
    shutil.rmtree(name)
    print("Каталог удален")

def search_file(name, path):
    for root, dirs, files in os.walk(path):
        if name in files:
            print("Найден файл:", os.path.join(root, name))

def menu():
    while True:
        print("\nФАЙЛОВЫЙ МЕНЕДЖЕР")
        print("1. Создать файл")
        print("2. Удалить файл")
        print("3. Переименовать файл")
        print("4. Копировать файл")
        print("5. Переместить файл")
        print("6. Создать каталог")
        print("7. Удалить каталог")
        print("8. Поиск файла")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            name = input("Имя файла: ")
            create_file(name)

        elif choice == "2":
            name = input("Имя файла: ")
            delete_file(name)

        elif choice == "3":
            old = input("Старое имя: ")
            new = input("Новое имя: ")
            rename_file(old, new)

        elif choice == "4":
            src = input("Источник: ")
            dst = input("Куда копировать: ")
            copy_file(src, dst)

        elif choice == "5":
            src = input("Источник: ")
            dst = input("Куда переместить: ")
            move_file(src, dst)

        elif choice == "6":
            name = input("Имя каталога: ")
            create_folder(name)

        elif choice == "7":
            name = input("Имя каталога: ")
            delete_folder(name)

        elif choice == "8":
            name = input("Имя файла: ")
            path = input("Путь поиска: ")
            search_file(name, path)

        elif choice == "0":
            break

menu()