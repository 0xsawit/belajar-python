class Person:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


def get_person_name(worker: Person):
    return worker.name


def get_person_age(worker: Person):
    return worker.age


harun = Person("Harun", 23)

print(get_person_name(harun))
print(get_person_age(harun))
