# КОСТЯНТИН ЛЕМЕШОК, ДЗ № 5 З КУРСУ PYTHON CORE

# У цій домашній роботі ми продовжимо розвивати нашого віртуального асистента з CLI інтерфейсом.
# Наш асистент вже вміє взаємодіяти з користувачем за допомогою командного рядка, отримуючи команди та аргументи, та виконуючи потрібні дії. У цьому завданні потрібно буде попрацювати над внутрішньою логікою асистента, над тим, як зберігаються дані, які саме дані і що з ними можна зробити.
# ☝ Саму логіку ми додамо в бота в наступному домашньому завданні.

# Застосуємо для цих цілей об'єктно-орієнтоване програмування. Спершу виділимо декілька сутностей (моделей), з якими працюватимемо.
#     У користувача буде адресна книга або книга контактів. Ця книга контактів містить записи. Кожен запис містить деякий набір полів.
# Таким чином ми описали сутності (класи), які необхідно реалізувати. Далі розглянемо вимоги до цих класів та встановимо їх взаємозв'язок, правила, за якими вони будуть взаємодіяти.
#     Користувач взаємодіє з книгою контактів, додаючи, видаляючи та редагуючи записи. Також користувач повинен мати можливість шукати в книзі контактів записи за одним або кількома критеріями (полями).
#     Про поля також можна сказати, що вони можуть бути обов'язковими (ім'я) та необов'язковими (телефон або email наприклад). Також записи можуть містити декілька полів одного типу (декілька телефонів наприклад). Користувач повинен мати можливість додавати/видаляти/редагувати поля у будь-якому записі.

# Технiчний опис завдання
# Розробіть систему для управління адресною книгою.

# Сутності:
#     Field: Базовий клас для полів запису.
#     Name: Клас для зберігання імені контакту. Обов'язкове поле.
#     Phone: Клас для зберігання номера телефону. Має валідацію формату (10 цифр).
#     Record: Клас для зберігання інформації про контакт, включаючи ім'я та список телефонів.
#     AddressBook: Клас для зберігання та управління записами.

# Функціональність:
#     AddressBook:Додавання записів.
#     Пошук записів за іменем.
#     Видалення записів за іменем.
#     Record:Додавання телефонів.
#     Видалення телефонів.
#     Редагування телефонів.
#     Пошук телефону.

# Рекомендації для виконання
# В якості старту ви можете взяти наступний базовий код для реалізації цього домашнього завдання:

# from collections import UserDict

# class Field:
#     def __init__(self, value):
#         self.value = value

#     def __str__(self):
#         return str(self.value)

# class Name(Field):
#     # реалізація класу
# 		pass

# class Phone(Field):
#     # реалізація класу
# 		pass

# class Record:
#     def __init__(self, name):
#         self.name = Name(name)
#         self.phones = []

#     # реалізація класу

#     def __str__(self):
#         return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

# class AddressBook(UserDict):
#     # реалізація класу
# 		pass


# Після реалізації ваш код має виконуватися наступним чином:

# # Створення нової адресної книги
#     book = AddressBook()

#     # Створення запису для John
#     john_record = Record("John")
#     john_record.add_phone("1234567890")
#     john_record.add_phone("5555555555")

#     # Додавання запису John до адресної книги
#     book.add_record(john_record)

#     # Створення та додавання нового запису для Jane
#     jane_record = Record("Jane")
#     jane_record.add_phone("9876543210")
#     book.add_record(jane_record)

#     # Виведення всіх записів у книзі
#     for name, record in book.data.items():
#         print(record)

#     # Знаходження та редагування телефону для John
#     john = book.find("John")
#     john.edit_phone("1234567890", "1112223333")

#     print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

#     # Пошук конкретного телефону у записі John
#     found_phone = john.find_phone("5555555555")
#     print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

#     # Видалення запису Jane
#     book.delete("Jane")


# Критерії оцінювання

# Клас AddressBook:
#     Реалізовано метод add_record, який додає запис до self.data.
#     Реалізовано метод find, який знаходить запис за ім'ям.
#     Реалізовано метод delete, який видаляє запис за ім'ям.

# Клас Record:
#     Реалізовано зберігання об'єкта Name в окремому атрибуті.
#     Реалізовано зберігання списку об'єктів Phone в окремому атрибуті.
#     Реалізовано методи для додавання - add_phone/видалення - remove_phone/редагування - edit_phone/пошуку об'єктів Phone - find_phone.

# Клас Phone:
#     ﻿Реалізовано валідацію номера телефону (має бути перевірка на 10 цифр).


from collections import UserDict
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class Field:
    """
    Base class for all record fields.
    """
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    """
    Class for storing a contact's name. It is a mandatory field.
    """
    pass

class Phone(Field):
    """
    Class for storing a phone number.
    Includes validation to ensure the number consists of exactly 10 digits.
    """
    def __init__(self, value):
        if not (isinstance(value, str) and value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must be a string of 10 digits.")
        super().__init__(value)

class Record:
    """
    Class for storing contact information, including a name and a list of phones.
    """
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number):
        """Adds a phone number to the contact's record."""
        phone = Phone(phone_number)
        self.phones.append(phone)

    def find_phone(self, phone_number):
        """Finds a phone number in the contact's record."""
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def edit_phone(self, old_phone_number, new_phone_number):
        """Edits an existing phone number in the contact's record."""
        phone_to_edit = self.find_phone(old_phone_number)
        if phone_to_edit:
            # Create a new Phone instance to validate the new number
            new_phone = Phone(new_phone_number)
            # Find the index and replace the object
            index = self.phones.index(phone_to_edit)
            self.phones[index] = new_phone
        else:
            logging.info(f"Phone number to edit '{old_phone_number}' not found. Editing skipped.")

    def remove_phone(self, phone_number):
        """Removes a phone number from the contact's record."""
        phone_to_remove = self.find_phone(phone_number)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)
        else:
            logging.info(f"Phone number to remove '{phone_number}' not found. Deletion skipped.")

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    """
    Class for storing and managing records in an address book.
    """
    def add_record(self, record: Record):
        """Adds a new record to the address book."""
        self.data[record.name.value] = record

    def find(self, name):
        """Finds a record by name."""
        return self.data.get(name)

    def delete(self, name):
        """Deletes a record by name."""
        if name in self.data:
            del self.data[name]

# --- DEMONSTRATION ---
if __name__ == '__main__':

    # Create a new address book
    book = AddressBook()

    # Create a record for John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Add John's record to the address book
    book.add_record(john_record)

    # Create and add a new record for Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Print all records in the book
    print("--- All Records ---")
    for name, record in book.data.items():
        print(record)
    print("-" * 20)

    # Find and edit a phone for John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print("--- John's Updated Record ---")
    print(john)
    print("-" * 20)

    # Find a specific phone in John's record
    found_phone = john.find_phone("5555555555")
    print(f"Found phone for {john.name.value}: {found_phone}")
    print("-" * 20)

    # Delete Jane's record
    book.delete("Jane")
    
    # Print all records after deletion
    print("--- All Records After Deletion ---")
    for name, record in book.data.items():
        print(record)
    print("-" * 20)