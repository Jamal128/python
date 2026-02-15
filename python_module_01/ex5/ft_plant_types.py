
class Plant:
    """ general plant class """
    def __init__(self, plant_name: str, plant_height: int, plant_age: int):
        self.plant_name = plant_name
        self.plant_height = plant_height
        self.plant_age = plant_age


class Flower(Plant):
    """ flower plant class """
    def __init__(self, plant_name: str, plant_height: int,
                 plant_age: int, plant_color: str):
        super().__init__(plant_name, plant_height, plant_age)
        self.plant_color = plant_color

    def bloom(self):
        """ simulate blooming """
        print(f"{self.plant_name} is blooming beautifully!")


class Tree(Plant):
    """ tree plant class """
    def __init__(self, plant_name: str, plant_height: int,
                 plant_age: int, trunk_diameter: int):
        super().__init__(plant_name, plant_height, plant_age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(f"{self.plant_name} provides 78 square meters of shade")


class Vegetable(Plant):
    def __init__(self, plant_name: str, plant_height: int, plant_age: int,
                 harvest_season: str, nutritional_value: str):
        super().__init__(plant_name, plant_height, plant_age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def nutritional_info(self):
        print(f"{self.plant_name} is rich in {self.nutritional_value}")


def main():
    print("=== Garden Plant Types ===\n")

    plants = [
        Flower("Rose", 25, 30, "red"),
        Flower("Tulip", 20, 25, "yellow"),
        Tree("Oak", 500, 1825, 50),
        Tree("Pine", 600, 2000, 40),
        Vegetable("Tomato", 80, 90, "summer", "vitamin C"),
        Vegetable("Carrot", 30, 70, "spring", "vitamin A"),
    ]

    for plant in plants:
        if isinstance(plant, Flower):
            print(f"{plant.plant_name} (Flower): {plant.plant_height}cm, "
                  f"{plant.plant_age} days, {plant.plant_color} color")
            plant.bloom()

        elif isinstance(plant, Tree):
            print(f"{plant.plant_name} (Tree): {plant.plant_height}cm, "
                  f"{plant.plant_age} days, {plant.trunk_diameter}cm diameter")
            plant.produce_shade()

        elif isinstance(plant, Vegetable):
            print(f"{plant.plant_name} (Vegetable): {plant.plant_height}cm, "
                  f"{plant.plant_age} days, {plant.harvest_season} harvest")
            plant.nutritional_info()

        print()


if __name__ == "__main__":
    main()
