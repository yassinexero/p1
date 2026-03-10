class Plant:

    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):

    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")

    def get_info(self) -> str:
        base_info = f"{self.name} (Flower): {self.height}cm, {self.age} days"
        return f"{base_info}, {self.color} color"


class Tree(Plant):

    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        shade_area = (self.trunk_diameter * self.height) // 100
        print(f"{self.name} provides {shade_area} square meters of shade")

    def get_info(self) -> str:
        info = f"{self.name} (Tree): {self.height}cm, {self.age} days"
        return f"{info}, {self.trunk_diameter}cm diameter"


class Vegetable(Plant):

    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def get_nutrition_info(self) -> None:
        print(f"{self.name} is rich in {self.nutritional_value}")

    def get_info(self) -> str:
        info = f"{self.name} (Vegetable): {self.height}cm, {self.age} days"
        return f"{info}, {self.harvest_season} harvest"


if __name__ == "__main__":
    print("=== Garden Plant Types ===\n")

    rose = Flower("Rose", 25, 30, "red")
    oak = Tree("Oak", 500, 1825, 50)
    tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin C")

    print(rose.get_info())
    rose.bloom()
    print()

    print(oak.get_info())
    oak.produce_shade()
    print()

    print(tomato.get_info())
    tomato.get_nutrition_info()
