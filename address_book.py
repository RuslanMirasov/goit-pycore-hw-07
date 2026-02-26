from collections import UserDict

# Field
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

# Name extends Field
class Name(Field):
    def __init__(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        super().__init__(value.strip())

# Phone extends Field
class Phone(Field):
    def __init__(self, value):
        if not self.validate(value):
            raise ValueError("Phone number must contain 10 digits.")
        super().__init__(value)

    @staticmethod
    def validate(value):
        return value.isdigit() and len(value) == 10

# Record
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # Add new phone
    def add_phone(self, phone):
        new_phone = Phone(phone)
        self.phones.append(new_phone)

    # Find existing phone
    def find_phone(self, phone):
        for existing_phone in self.phones:
            if existing_phone.value == phone:
                return existing_phone
        raise ValueError("Phone not found.")

    # Remove existing phone
    def remove_phone(self, phone):
        existing_phone = self.find_phone(phone)
        self.phones.remove(existing_phone)

    # Change existing phone
    def edit_phone(self, old_phone, new_phone):
        existing_phone = self.find_phone(old_phone)
        existing_phone.value = Phone(new_phone).value

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

# AddressBook extends UserDict
class AddressBook(UserDict):

    def add_record(self, record):
        if record.name.value in self.data:
            raise KeyError(f"Record with name '{record.name.value}' already exists.")
        self.data[record.name.value] = record

    def find(self, name):
        if name not in self.data:
            raise KeyError(f"Record with name '{name}' not found.")
        return self.data[name]


    def delete(self, name):
        if name not in self.data:
            raise KeyError(f"Record with name '{name}' not found.")
        del self.data[name]

    def __str__(self):
        if not self.data:
            return "Address book is empty."
        return "\n".join(str(record) for record in self.data.values())