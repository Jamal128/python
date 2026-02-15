
class Plant:
    """Class to store plant data"""
    def __init__(self, plant_name: str, plant_height: int, plant_age: int):
        self.plant_name = plant_name
        self.plant_height = plant_height
        self.plant_age = plant_age


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant1 = Plant("Rose", 25, 30)
    plant2 = Plant("Sunflower", 80, 45)
    plant3 = Plant("Cactus", 15, 120)
    print(f"{plant1.plant_name}: {plant1.plant_height}cm, "
          f"{plant1.plant_age} days old")
    print(f"{plant2.plant_name}: {plant2.plant_height}cm, "
          f"{plant2.plant_age} days old")
    print(f"{plant3.plant_name}: {plant3.plant_height}cm, "
          f"{plant3.plant_age} days old")
