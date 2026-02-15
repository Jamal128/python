
class SecurePlant:
    """Class to store plant data with security features"""
    def __init__(self, plant_name: str):
        self.plant_name = plant_name
        self._plant_height = 0
        self._plant_age = 0

    def set_height(self, height: int):
        """Set the height of the plant with security checks"""
        if height < 0:
            print(f"Invalid operation attempted: "
                  f"height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self._plant_height = height
            print(f"Height updated: {height}cm [OK]")

    def set_age(self, age: int):
        """Set the age of the plant with security checks"""
        if age < 0:
            print(f"Invalid operation attempted: "
                  f"age {age} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self._plant_age = age
            print(f"Age updated: {age} days [OK]")

    def get_height(self):
        return self._plant_height

    def get_age(self):
        return self._plant_age

    def get_info(self):
        return (f"Current plant: {self.plant_name} "
                f"({self._plant_height}cm, {self._plant_age} days)")


def main():
    print("=== Garden Security System ===")
    plant = SecurePlant("Rose")
    print(f"Plant created: {plant.plant_name}")
    plant.set_height(25)
    plant.set_age(30)
    print()
    plant.set_height(-5)

    print()
    print(plant.get_info())


if __name__ == "__main__":
    main()
