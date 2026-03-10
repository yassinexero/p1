class SecurePlant:

    def __init__(self, name: str, height: int, age: int) -> None:
        self.__name = name
        self.__height = height
        self.__age = age

    def get_name(self) -> str:
        return self.__name

    def get_height(self) -> int:
        return self.__height

    def get_age(self) -> int:
        return self.__age

    def set_height(self, height: int) -> None:

        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected\n")
        else:
            self.__height = height

    def set_age(self, age: int) -> None:

        if age < 0:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected\n")
        else:
            self.__age = age

    def get_info(self) -> str:
        return f"{self.__name} ({self.__height}cm, {self.__age} days)"


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = SecurePlant("Rose", 25, 30)
    print(f"Plant created: {rose.get_name()}")

    rose.set_height(25)
    print(f"Height updated: {rose.get_height()}cm [OK]")

    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days [OK]\n")

    rose.set_height(-5)

    print(f"Current plant: {rose.get_info()}")
