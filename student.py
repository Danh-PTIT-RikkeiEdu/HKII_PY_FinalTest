from base import LibraryEntity


class Person(LibraryEntity):
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def show_info(self):
        print(f"{self.id} | {self.name}")


class Student(Person):
    def __init__(self, id, name, class_name):
        super().__init__(id, name)
        self.class_name = class_name

    def show_info(self):
        print(f"{self.id} | {self.name} | {self.class_name}")
