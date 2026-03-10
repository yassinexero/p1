class Plant:

    def grow(self) -> None:
        self.height = self.height + 1

    def age(self) -> None:
        self.age_days = self.age_days + 1

    def get_info(self) -> str:
        return f"{self.name}: {self.height}cm, {self.age_days} days old"


if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.age_days = 30

    print("=== Day 1 ===")
    print(rose.get_info())

    initial_height = rose.height

    for day in range(7):
        rose.grow()
        rose.age()

    print("=== Day 7 ===")
    print(rose.get_info())

    growth = rose.height - initial_height
    print(f"Growth this week: +{growth}cm")
