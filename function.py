def full_name(first_name: str, last_name: str = "Guest") -> str:
    return first_name + " " + last_name


print(full_name("harun", "al rasyid"))
print(full_name("yes"))


def i_like_fruits(name: str, *fruits: str):
    for fruit in fruits:
        print(fruit)


i_like_fruits("Harun", "Strawberry", "Mangga", "Apel")


def print_person(name: str, **bio):
    print(name + "'s data: \n")
    for k, v in bio.items():
        print(k + ": " + str(v))


print_person("Harun", height=179.9, gender="male", address="Indonesia")
