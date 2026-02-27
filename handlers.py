from functools import wraps
from address_book import BotError, Record

# Декоратор для обробки помилок введення користувача
def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except BotError as error:
            return str(error)

        except ValueError:
            return "Give me name and phone please."

        except KeyError:
            return "Contact not found."

        except IndexError:
            return "Enter user name."

    return inner

# Функція розбору введеної команди
def parse_input(user_input):
   cmd, *args = user_input.split()
   cmd = cmd.strip().lower()
   return cmd, *args

# Обробник команди додавання контакту
@input_error
def add_contact(args, book):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."

    if phone:
        record.add_phone(phone)

    return message

# Обробник команди зміни контакту
@input_error
def change_contact(args, book):
    name, old_phone, new_phone = args
    record = book.find(name)

    if record is None:
        raise BotError("Contact not found.")

    record.edit_phone(old_phone, new_phone)
    return "Contact updated."

# Обробник команди перегляду телефону контакту
@input_error
def show_phone(args, book):
    name = args[0]
    record = book.find(name)

    if record is None:
        raise BotError("Contact not found.")

    return "; ".join(p.value for p in record.phones)

# Обробник команди виведення всіх контактів  
@input_error
def show_all(args, book):
    if not book.data:
        return "No contacts found."
    return str(book)

# Обробник команди додавання дня народження контакту
@input_error
def add_birthday(args, book):
    name, birthday = args
    record = book.find(name)

    if record is None:
        raise BotError("Contact not found.")

    record.add_birthday(birthday)
    return "Birthday added."

# Обробник команди перегляду дня народження контакту
@input_error
def show_birthday(args, book):
    name = args[0]
    record = book.find(name)

    if record is None:
        raise BotError("Contact not found.")

    if record.birthday is None:
        raise BotError("Birthday not set.")

    return record.birthday.value.strftime("%d.%m.%Y")

# Обробник команди виведення найближчих днів народження
@input_error
def birthdays(args, book):
    upcoming = book.get_upcoming_birthdays()

    if not upcoming:
        return "No upcoming birthdays."

    result = ""
    for item in upcoming:
        result += f"{item['name']}: {item['congratulation_date']}\n"

    return result.strip()