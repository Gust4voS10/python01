class plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name: str = name
        self.height: int = height
        self.age: int = age


class flower(plant):
    def __init__(self, name: str, height: int, age: int, color: str,
                 flowering_state: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.flowering_state = flowering_state

    def bloom(self):
        if self.flowering_state == "It hasn't started to bloom yet":
            self.flowering_state = "is blooming beautifully!"
            print("[asking the rose to bloom]")
        else:
            print("[this flower has already bloomed]")

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days, ")
        print(f"color: {self.color}")
        print(f"{self.name} is {self.flowering_state}")


class tree(plant):
    def __init__(self, name: str, height: int, age: int, trunk_d: int) -> None:
        super().__init__(name, height, age)
        self.diameter = trunk_d

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days")
        print(f"trunk diameter: {self.diameter:.1f}cm")

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(f"tree {self.name} now produces a shade of "
              f"{self.height:.1f}cm long and {self.diameter:.1f}cm wide")


class vegetable(plant):
    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: int,
                 growth: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        self.growth = growth

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days")
        print(f"harvest season: {self.harvest_season}")
        print(f"nutritional value: {self.nutritional_value}")

    def grow(self, days: int) -> None:
        print(f"[make {self.name} grow and age for {days} days]")
        self.age += days
        self.height += (days * self.growth)
        self.nutritional_value += (days * 1)


if __name__ == "__main__":
    rose = flower("Rose", 25, 30, "Red", "It hasn't started to bloom yet")
    sunflower = flower("Sunflower", 80, 30, "Yellow", "blooming beautifully!")
    oak = tree("Oak", 200, 365, 5)
    pine = tree("Pine", 150, 730, 12)
    tomato = vegetable("Tomato", 60, 90, "April", 0, 1)
    potato = vegetable("Potato", 40, 120, "March", 2, 1)
    print("=== Garden Plant Types ===\n")
    print("=== Flowers")
    rose.show()
    rose.bloom()
    rose.show()
    print()
    sunflower.show()
    sunflower.bloom()
    sunflower.show()
    print("\n=== Trees")
    oak.show()
    oak.produce_shade()
    print()
    pine.show()
    pine.produce_shade()
    print("\n=== Vegetables")
    tomato.show()
    tomato.grow(20)
    tomato.show()
    print()
    potato.show()
    potato.grow(10)
    potato.show()
