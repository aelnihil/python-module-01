class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 0.8) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self._growth_rate: float = growth_rate
        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> bool:
        """Set the height if valid, otherwise print an error."""
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def set_age(self, age: int) -> bool:
        """Set the age if valid, otherwise print an error."""
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            return False
        self._age = age
        return True

    def grow(self) -> None:
        self._height += self._growth_rate

    def age(self, days: int = 1) -> None:
        self._age += days

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()

    if rose.set_height(25):
        print(f"Height updated: {rose.get_height():g}cm")
    else:
        print("Height update rejected")
    if rose.set_age(30):
        print(f"Age updated: {rose.get_age()} days")
    else:
        print("Age update rejected")
    print()

    if rose.set_height(-5):
        print(f"Height updated: {rose.get_height():g}cm")
    else:
        print("Height update rejected")
    if rose.set_age(-10):
        print(f"Age updated: {rose.get_age()} days")
    else:
        print("Age update rejected")
    print()

    print("Current state: ", end="")
    rose.show()
