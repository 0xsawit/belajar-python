from typing import Annotated


def say_hello(name: Annotated[str, "Nama panggilan pengguna"]):
    print("Hello " + name)


say_hello("Harun")
