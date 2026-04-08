class plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_plant = age
        self.starting_height = height
        self.starting_age = age
        self.growth = 0.5

    def show(self) -> str:
        return f"{self.name}: {self.height}cm, {self.age_plant} days old"

    def grow(self, days: float) -> None:
        self.height += self.growth * days

    def age(self) -> None:
        self.age_plant += 1


if __name__ == "__main__":
    plants_list = [
        plant("Rose", 25.0, 30),
        plant("Sunflower", 80.0, 30),
        plant("Cactus", 15.0, 120),
        plant("Tulip", 20.0, 25),
        plant("Daisy", 10.0, 20)
    ]
    print("=== Plant Factory Output ===")
    for plants in plants_list:
        print(f"created: {plants.show()}")
