
class Plant:
    """Class to store plant data"""
    def __init__(self, plant_name: str, plant_height: int, plant_age: int):
        self.plant_name = plant_name
        self.plant_height = plant_height
        self.plant_age = plant_age

    def grow(self):
        """Increase the plant's height by one cm"""
        self.plant_height += 1

    def age(self):
        """Increase the plant's age by one day"""
        self.plant_age += 1

    def get_info(self):
        """Return formatted plant information"""
        return (f"{self.plant_name}: {self.plant_height}cm, "
                f"{self.plant_age} days old")


if __name__ == "__main__":
    print("=== Day 1 ===")
    plant = Plant("Rose", 25, 30)
    print(plant.get_info())
    for day in range(1, 7):
        plant.grow()
        plant.age()
    print("=== Day 7 ===")
    print(plant.get_info())
    print("Growth this week: +6cm")
