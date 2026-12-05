class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant1 = Plants("Rose", 25, 30)
    plant2 = Plants("SunFlower", 80, 45)
    plant3 = Plants("Catus", 15, 120)
    plant1.show()
    plant2.show()
    plant3.show()
