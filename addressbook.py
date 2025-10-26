from collections import UserDict
from typing import Optional, List

from fields import *


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone: str) -> None:
        self.phones.append(Phone(phone))

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        self.phones.remove(Phone(old_phone))
        self.phones.append(Phone(new_phone))

    def remove_phone(self, phone: str) -> None:
        self.phones.remove(Phone(phone))

    def contains_phone(self, phone: str) -> bool:
        return phone in self.phones

    def add_birthday(self, birthday: str) -> None:
        self.birthday = Birthday(birthday)

    def __str__(self):
        name = self.name.value
        phones = '; '.join(p.value for p in self.phones)
        birthday = self.birthday.value.strftime("%d.%m.%Y") if self.birthday else "None"
        return f"Contact name: {name}, phones: {phones}, birthday: {birthday}"


class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        self[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        return self.get(name, None)

    def delete(self, name: str) -> None:
        del self[name]

    def all(self) -> List[Record]:
        return list(self.values())