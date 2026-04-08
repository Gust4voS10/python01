
class plant:

    def __init__(self, name: str, heigth: int, age: int) -> None:
        self.name = name
        self.heigth = heigth
        self.age = age

    def show(self):
        return f"{self.name}: {self.heigth}cm, {self.age} days old"


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant_list: list[plant] = [
        plant("Rose", 25, 30),
        plant("Sunflower", 80, 30),
        plant("cactus", 15, 120)
        ]
    for plants in plant_list:
        print(plants.show())
