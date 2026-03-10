class Plant:
    pass


if __name__ == "__main__":
    rose = Plant()
    sunflower = Plant()
    cactus = Plant()

    rose.name = "Rose"
    rose.height = 25
    rose.age = 30

    sunflower.name = "Sunflower"
    sunflower.height = 80
    sunflower.age = 45

    cactus.name = "Cactus"
    cactus.height = 15
    cactus.age = 120

    print("=== Garden Plant Registry ===")
    print(f"{rose.name}: {rose.height}cm, {rose.age} days old")
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.age} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.age} days old")
