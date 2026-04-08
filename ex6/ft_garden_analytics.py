class plant:
    class stats:
        def __init__(self, plant_name: str):
            self.plant_name: str = plant_name
            self._grow_count: int = 0
            self._show_count: int = 0
            self._count_age: int = 0

        def statistics(self) -> None:
            print(f"[statistics for {self.plant_name}]")
            print(f"Stats:  {self._grow_count} grow,  "
                  f"{self._count_age} age, {self._show_count} show")

    def __init__(self, name: str, height: float, age: float) -> None:
        self.name: str = name
        self.height: float = height
        self.age: float = age
        self.status = self.stats(name)

    @staticmethod
    def plant_year(age: float) -> bool:
        if age > 365:
            return True
        else:
            return False

    def set_height(self, height: int) -> None:
        if height < 0:
            print(f" operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.height = height
            print(f"Height updated: {height}cm")

    def set_age(self, age: float) -> None:
        if age < 0:
            print(f" operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.age = age
            print(f"Age updated: {age} days")

    def show(self) -> None:
        self.status._show_count += 1
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days")

    @classmethod
    def anonymous(cls) -> "plant":
        return cls(name="Anonymous", height=0, age=0)


class flower(plant):
    def __init__(self, name: str, height: float, age: float, color: str,
                 flowering_state: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.flowering_state = flowering_state

    def bloom(self) -> None:
        self.flowering_state = "is blooming beautifully!"

    def grow(self, height_increase: float) -> None:
        self.status._grow_count += 1
        self.height += height_increase

    def set_age(self, days: float) -> None:
        self.status._count_age += 1
        self.age += days

    def grow_and_bloom(self, height_increase: float) -> None:
        self.grow(height_increase)
        self.bloom()
        print(f"[asking the {self.name} to grow and bloom]")

    def show(self) -> None:
        super().show()
        print(f"color: {self.color}")
        print(f"{self.name} {self.flowering_state}")


class tree(plant):
    def __init__(self, name: str, height: float, age: float,
                 trunk_d: float) -> None:
        super().__init__(name, height, age)
        self.diameter = trunk_d
        self._shade_count: int = 0

    def show(self) -> None:
        super().show()
        print(f"trunk diameter: {self.diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._shade_count += 1
        print("[asking the oak to produce shade]")
        print(f"tree {self.name} now produces a shade of "
              f"{self.height:.1f}cm long and {self.diameter:.1f}cm wide")

    def statistics(self) -> None:
        print(f"[statistics for {self.name}]")
        print(f"Stats:  {self.status._grow_count} grow,  "
              f"{self.status._count_age} age, {self.status._show_count} show")
        print(f"{self._shade_count} shade")


class seed(flower):
    def __init__(self, name: str, height: float, age: float, color: str,
                 flowering_state: str) -> None:
        super().__init__(name, height, age, color, flowering_state)
        self.num_seed = 0
        self.growth = 1.5

    def show(self) -> None:
        super().show()
        print(f"color: {self.color}")
        print(f"{self.name} is {self.flowering_state}")
        print(f"seeds: {self.num_seed}")

    def bloom(self) -> None:
        self.flowering_state = "is blooming beautifully!"

    def grow_and_bloom(self, days):
        print(f"[make {self.name} grow, age and bloom]")
        self.grow(days)
        self.bloom()
        self.collect_seed()

    def collect_seed(self) -> None:
        if self.flowering_state == "is blooming beautifully!":
            self.num_seed += 42

    def grow(self, days: float) -> None:
        self.status._grow_count += 1
        self.status._count_age += 1
        self.age += days
        self.height += (days * self.growth)


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("====== Check year-old")
    plant1 = plant("Plant1", 10, 200)
    plant2 = plant("Plant2", 20, 400)
    print(f"Is {plant1.age} "
          f"days more than a year? -> {plant1.plant_year(plant1.age)}")
    print(f"Is {plant2.age} "
          f"days more than a year? -> {plant2.plant_year(plant2.age)}")

    rose = flower("Rose", 15, 10, "Red", "has not bloomed yet")
    sunflower = seed("Sunflower", 80, 45, "Yellow",
                     "has not bloomed yet")
    oak = tree("Oak", 200, 365, 5)
    pine = tree("Pine", 150, 730, 12)
    print("\n=== Flowers")
    rose.show()
    rose.grow_and_bloom(8)
    rose.status.statistics()
    rose.show()
    print("\n=== Trees")
    oak.show()
    oak.statistics()
    oak.produce_shade()
    oak.statistics()
    print("\n=== Seed")
    sunflower.show()
    sunflower.grow_and_bloom(20)
    sunflower.show()
    sunflower.status.statistics()
    print("\n=== Anonymous")
    anonymous_plant = plant.anonymous()
    anonymous_plant.show()
    anonymous_plant.status.statistics()
