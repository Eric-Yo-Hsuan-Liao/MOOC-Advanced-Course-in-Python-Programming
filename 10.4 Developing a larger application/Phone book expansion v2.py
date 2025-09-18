

class Person:
    def __init__(self, name: str):
        self.person_name = name
        self.p_numbers = []
        self.p_address = None

    def name(self):
        return self.person_name
    
    def numbers(self):
        return self.p_numbers
    
    def address(self):
        return self.p_address

    def add_number1(self, number: str):
        self.p_numbers.append(number)
    
    def add_address1(self, address: str):
        self.p_address = address


class PhoneBook:
    def __init__(self):
        self.__persons = {}

    def add_number(self, name: str, number: str):
        if not name in self.__persons:
            # add a new dictionary entry with an empty list for the numbers
            self.__persons[name] = Person(name)

        self.__persons[name].add_number1(number)

    def get_numbers(self, name: str):
        if not name in self.__persons:
            return None
        if len(self.__persons[name].p_numbers) == 0:
            return None
        return self.__persons[name].p_numbers
    
    def add_address(self, name: str, address: str):
        if not name in self.__persons:
            self.__persons[name] = Person(name)
        self.__persons[name].add_address1(address)
    
    def get_address(self, name: str):
        if not name in self.__persons:
            return None
        return self.__persons[name].p_address


class PhoneBookApplication:
    def __init__(self):
        self.__phonebook = PhoneBook()

    def help(self):
        print("commands: ")
        print("0 exit")
        print("1 add entry")
        print("2 search")
        print("3 add address")

    def add_entry(self):
        name = input("name: ")
        number = input("number: ")
        self.__phonebook.add_number(name, number)

    def search(self):
        name = input("name: ")
        numbers = self.__phonebook.get_numbers(name)
        if numbers is None: 
            print("number unknown")
        else:
            for number in numbers:
                print(number)
        address = self.__phonebook.get_address(name)
        if address == None:
            print("address unknown")
            return
        else:
            print(address)
    
    def add_address(self):
        name = input("name: ")
        address = input("address: ")
        self.__phonebook.add_address(name, address)

    def execute(self):
        self.help()
        while True:
            print("")
            command = input("command: ")
            if command == "0":
                break
            elif command == "1":
                self.add_entry()
            elif command == "2":
                self.search()
            elif command == "3":
                self.add_address()
            else:
                self.help()


app = PhoneBookApplication()
app.execute()

