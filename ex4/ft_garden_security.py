class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def set_height(self, height: int) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def get_height(self) -> int:
        return self._height

    def get_age(self) -> int:
        return self._age


if __name__ == "__main__":
    plant = Plant("Rose", 15, 10)
    print("=== Garden Security system ===")
    print(f"Plant created: {plant.name}: {plant.get_height()}cm, "
          f"{plant.get_age()} days old\n")
    plant.set_height(25)
    plant.set_age(30)
    print()
    plant.set_height(-5)
    plant.set_age(-10)
    print(f"\nCurrent state: {plant.name}: "
          f"{plant.get_height():.1f}cm, {plant.get_age()} days old")
