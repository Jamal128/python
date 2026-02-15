class GardenError(Exception):
    pass


class GardenManager:

    def __init__(self):
        self.plants = {}

    def add_plants(self, name, water_level, sunlight_hours):
        try:
            if not name.strip():
                raise GardenError("Plant name cannot be empty!")

            self.plants[name] = {
                                "water_level": water_level,
                                "sunlight_hours": sunlight_hours
                                }
            print(f"Added {name} successfully")
        except GardenError as e:
            print("Error adding plant:", e)

    def water_plants(self, plants_list, water_tank_level):
        if len(plants_list) > water_tank_level:
            raise GardenError("Not enough water in tank")
        try:
            print("Opening watering system")
            for plant in plants_list:
                if plant is None:
                    raise GardenError("Cannot water None - invalid plant!")
                print(f"Watering {plant} - success")
        except GardenError as e:
            print("Error:", e)
        finally:
            print("Closing watering system (cleanup)")

    def check_health(self, plant):
        try:
            water_level = self.plants[plant]["water_level"]
            sunlight_hours = self.plants[plant]["sunlight_hours"]
            if water_level < 1:
                raise GardenError(f"Water level {water_level}"
                                  "is too low (min 1)")
            if water_level > 10:
                raise GardenError(f"Water level {water_level}"
                                  " is too high (max 10)")
            if sunlight_hours < 2:
                raise GardenError(f"Sunlight hours {sunlight_hours}"
                                  " is too low (min 2)")
            if sunlight_hours > 12:
                raise GardenError(f"Sunlight hours {sunlight_hours}"
                                  " is too high (max 12)")
            print(f"{plant}: healthy (water: {water_level},"
                  " sun: {sunlight_hours})")
        except GardenError as e:
            print(f"Error checking {plant}: {e}")


def main():
    print("=== Garden Management System ===")
    manager = GardenManager()

    print("\nAdding plants to garden...")
    manager.add_plants("tomato", 5, 8)
    manager.add_plants("lettuce", 15, 8)
    manager.add_plants("", 5, 5)

    print("\nWatering plants...")
    manager.water_plants(["tomato", "lettuce"], 5)

    print("\nChecking plant health...")
    manager.check_health("tomato")
    manager.check_health("lettuce")

    print("\nTesting error recovery...")
    try:
        manager.water_plants(["tomato", "lettuce"], 1)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
        print("System recovered and continuing...")

    print("\nGarden management system test complete!")


if __name__ == "__main__":
    main()
