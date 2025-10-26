import pickle
from typing import Tuple
from handlers import CommandController
from addressbook import AddressBook
from hw06.exceptions import AbortMainLoop


class MainController:

    __address_book_file_name = "address_book.pkl"

    def __init__(self):
        self.address_book = self.__load_address_book()
        self.command_controller = CommandController(self.address_book)
        self.command_registry = {
            "hello": self.command_controller.hello_command_handler,
            "add": self.command_controller.add_command_handler,
            "change": self.command_controller.change_command_handler,
            "phone": self.command_controller.phone_command_handler,
            "all": self.command_controller.all_command_handler,
            "add-birthday": self.command_controller.add_birthday_command_handler,
            "show-birthday": self.command_controller.show_birthday_command_handler,
            "upcoming-birthdays": self.command_controller.upcoming_birthdays_command_handler,
            "close": self.command_controller.exit_command_handler,
            "exit": self.command_controller.exit_command_handler,
        }

    def main_loop(self):
        print("Welcome to the assistant bot!")
        while True:
            user_input = input("Enter a command: \n")
            command, arguments = self.__parse_input(user_input)
            try:
                command_result = self.__call_command(command, arguments)
                print(command_result + "\n")
            except AbortMainLoop:
                self.__save_address_book()
                break

    def __parse_input(self, user_input: str) -> Tuple[str, list[str]]:
        command, *arguments = user_input.split(" ")
        return command.lower(), arguments


    def __call_command(self, command_name, arguments) -> str:
        if command_name not in self.command_registry:
            return "Invalid command."
        command_handler = self.command_registry[command_name]
        return command_handler(*arguments)


    def __save_address_book(self):
        with open(self.__address_book_file_name, "wb") as f:
            pickle.dump(self.address_book, f)


    def __load_address_book(self) -> AddressBook:
        try:
            with open(self.__address_book_file_name, "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return AddressBook()



if __name__ == "__main__":
    main_controller = MainController()
    main_controller.main_loop()
