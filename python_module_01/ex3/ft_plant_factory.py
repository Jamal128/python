
class Plant:
    """Class to store plant data"""
    def __init__(self, plant_name: str, plant_height: int, plant_age: int):
        self.plant_name = plant_name
        self.plant_height = plant_height
        self.plant_age = plant_age


plants_data = {
        "Rose": {"height": 25, "age": 30},
        "Oak": {"height": 200, "age": 365},
        "Cactus": {"height": 5, "age": 90},
        "Sunflower": {"height": 80, "age": 45},
        "Fern": {"height": 15, "age": 120}
    }

if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    for plant_name, data in plants_data.items():
        plant = Plant(plant_name, data["height"], data["age"])
        print(f"Created: {plant.plant_name} ({plant.plant_height}cm, "
              f"{plant.plant_age} days)")

    print("\nTotal plants created:", len(plants_data))
