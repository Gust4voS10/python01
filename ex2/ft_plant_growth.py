class plant:

    def __init__(self, name: str, height: int, age: int, growth: int) -> None:
        self.name = name
        self.height = height
        self.age_plant = age
        self.growth = growth

    def grow(self) -> None:
        self.height += self.growth

    def age(self) -> None:
        self.age_plant += 1

    def show(self) -> str:
        return f"{self.name}: {self.height:.1f}cm, {self.age_plant} days old"


if __name__ == "__main__":
    plants: list = [plant("Rose", 25, 30, 1)]
    print("=== Garden Plant Growth ===")
    for p in plants:
        print(p.show())
    height_start = [h.height for h in plants]
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        for p in plants:
            p.grow()
            p.age()
            print(p.show())
    i = 0
    for p in plants:
        print(f"Growth this week: +{p.height - height_start[i]:.1f}cm")
        i += 1
