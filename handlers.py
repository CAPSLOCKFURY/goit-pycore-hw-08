import functools
from collections.abc import Callable
from datetime import date, timedelta

from addressbook import *
from hw06.exceptions import AbortMainLoop

default_unexpected_exception_handler: Callable[[Exception], str] = lambda e: "Unexpected exception occurred:" + str(e)


def command_handler(invalid_usage_error_message: str,
                    unexpected_exception_message_handler: Callable[[Exception], str] = default_unexpected_exception_handler):
    def decorator(func: Callable[..., str]):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except TypeError:
                return invalid_usage_error_message
            except InvalidPhoneNumberException:
                return "Invalid phone number format, must be 10 numbers"
            except InvalidBirthdayFormatException:
                return "Invalid birthday format, must be 'DD.MM.YYYY'"
            except AbortMainLoop as e:
                raise e
            except Exception as e:
                return unexpected_exception_message_handler(e)
        return wrapper

    return decorator


class CommandController:

    def __init__(self, address_book: AddressBook):
        self.address_book = address_book

    @command_handler(invalid_usage_error_message="Invalid command usage, hello command doesn't take any arguments")
    def hello_command_handler(self) -> str:
        return "How can I help you?"


    @command_handler(invalid_usage_error_message="Invalid command usage, correct usage: add [name] [number]")
    def add_command_handler(self, name: str, number: str) -> str:
        existing_record = self.address_book.find(name)
        record = existing_record if existing_record else Record(name)
        record.add_phone(number)
        self.address_book.add_record(record)
        return "Successfully saved phone number"


    @command_handler(invalid_usage_error_message="Invalid command usage, correct usage: change [name] [old number] [new number]")
    def change_command_handler(self, name: str, old_number: str, new_number: str) -> str:
        record = self.address_book.find(name)
        if not record:
            return f"Record for name {name}, doesn't exist"
        else:
            if record.contains_phone(old_number):
                record.edit_phone(old_number, new_number)
                return "Successfully changed phone number"
            else:
                return f"Old number {old_number} doesn't exist for record with name {name}"


    @command_handler(invalid_usage_error_message="Invalid command usage, correct usage: phone [name]")
    def phone_command_handler(self, name: str) -> str:
        record = self.address_book.find(name)
        if not record:
            return f"Phone number for name {name}, doesn't exist"
        else:
            phones_string = "; ".join(record.phones)
            return f"Phone numbers for name {name} are '{phones_string}'"


    @command_handler(invalid_usage_error_message="Invalid command usage, all command doesn't take any arguments")
    def all_command_handler(self) -> str:
        records = self.address_book.all()
        if len(records) == 0:
            return "No saved records"
        else:
            records_string = "\n".join(map(str, records))
            return "All saved records: \n" + records_string


    @command_handler(invalid_usage_error_message="Invalid command usage, correct usage add-birthday [name] [birthday]")
    def add_birthday_command_handler(self, name: str, birthday: str) -> str:
        record = self.address_book.find(name)
        if not record:
            return f"Record for name {name}, doesn't exist"
        else:
            record.add_birthday(birthday)
            self.address_book.add_record(record)
            return "Successfully saved birthday"


    @command_handler(invalid_usage_error_message="Invalid command usage, correct usage show-birthday [name] [birthday]")
    def show_birthday_command_handler(self, name: str) -> str:
        record = self.address_book.find(name)
        if not record:
            return f"Record for name {name}, doesn't exist"
        else:
            return f"Birthday for name {name} is: {record.birthday}"


    @command_handler(invalid_usage_error_message="Invalid command usage, upcoming-birthdays command doesn't take any arguments")
    def upcoming_birthdays_command_handler(self) -> str:
        today = datetime.today().date()
        records_with_birthdays = list(filter(lambda record: record.birthday is not None, self.address_book.all()))
        upcoming = []

        for record in records_with_birthdays:
            birthday = record.birthday.value
            birthday_this_year = self.__get_birthday_this_year(birthday, today)

            days_to_birthday_this_year = (birthday_this_year - today).days
            if 0 <= days_to_birthday_this_year <= 7:
                congratulation_date = self.__get_congratulation_date(birthday)
                upcoming.append((record,congratulation_date.strftime("%d.%m.%Y")))

        if len(upcoming) == 0:
            return "No upcoming birthdays"
        else:
            return "Upcoming birthdays: \n" + "\n".join(f"Name: {record_with_congratulation_date[0].name.value}, congratulation date: {record_with_congratulation_date[1]}" for record_with_congratulation_date in upcoming)


    @command_handler(invalid_usage_error_message="Invalid command usage, exit or close command doesn't take any arguments")
    def exit_command_handler(self) -> str:
        raise AbortMainLoop()


    def __get_birthday_this_year(self, birthday: date, today: date) -> date:
        birthday_this_year = birthday.replace(year=today.year)
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        return birthday_this_year


    def __get_congratulation_date(self, birthday: date) -> date:
        if birthday.weekday() == 5:  # субота
            return birthday + timedelta(days=2)
        elif birthday.weekday() == 6:  # неділя
            return birthday + timedelta(days=1)
        else:
            return birthday
