from datetime import datetime


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, name: str):
        super().__init__(name)


class Phone(Field):
    def __init__(self, phone_number: str):
        self.__validate_phone_number(phone_number)
        super().__init__(phone_number)

    def __validate_phone_number(self, phone_number: str):
        if len(phone_number) != 10:
            raise InvalidPhoneNumberException
        if not phone_number.isdigit():
            raise InvalidPhoneNumberException


class Birthday(Field):
    def __init__(self, value):
        try:
            date_string = datetime.strptime(value, "%d.%m.%Y").date()
            super().__init__(date_string)
        except ValueError:
            raise InvalidBirthdayFormatException("Invalid date format. Use DD.MM.YYYY")


class InvalidPhoneNumberException(Exception):
    pass


class InvalidBirthdayFormatException(Exception):
    def __init__(self, message: str):
        super().__init__(message)


