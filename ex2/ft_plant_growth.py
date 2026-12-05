class Plant:
    def __init__(self, name: str, height: float, days_old: int,
                 growth_rate: float):
        self.name = name
        self.height = height
        self.days_old = days_old
        self.growth_rate = growth_rate

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.days_old} days old")

    def grow(self):
        self.height += self.growth_rate

    def age(self):
        self.days_old += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant("Rose", 25.0, 30, 0.8)

    rose.show()
    initial_height = rose.height

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()

    total_growth = round(rose.height - initial_height, 1)
    print(f"Growth this week: {total_growth}cm")
