class Plant:
    """Base plant class representing a generic garden plant."""

    def __init__(self, name: str, height: int):
        """
        Initialize a plant.
        """
        self.name = name
        self.height = height

    def grow(self) -> None:
        """Make the plant grow by 1cm."""
        self.height += 1
        print(f"{self.name} grew 1cm")

    def __str__(self) -> str:
        """String representation of the plant."""
        return f"{self.name}: {self.height}cm"


class FloweringPlant(Plant):
    """A plant that can produce flowers."""

    def __init__(self, name: str, height: int,
                 flower_color: str):
        """
        Initialize a flowering plant.
        """
        super().__init__(name, height)
        self.flower_color = flower_color
        self.is_blooming = True

    def __str__(self) -> str:
        """String representation including flower information."""
        bloom_status = "blooming" if self.is_blooming else "not blooming"
        return (
            f"{self.name}: {self.height}cm, "
            f"{self.flower_color} flowers ({bloom_status})"
                )


class PrizeFlower(FloweringPlant):
    """A prize-winning flowering plant with competition points."""

    def __init__(self, name: str, height: int,
                 flower_color: str, prize_points: int):
        """
        Initialize a prize flower.
        """
        super().__init__(name, height, flower_color)
        self.prize_points = prize_points

    def __str__(self) -> str:
        """String representation including prize information."""
        base_str = super().__str__()
        return f"{base_str}, Prize points: {self.prize_points}"


class GardenManager:
    """
    Manages multiple gardens and provides analytics.
    """

    all_gardens = []

    class GardenStats:
        """
        Nested helper class for calculating garden statistics.
        """

        def __init__(self, plants: list):
            """
            Initialize statistics calculator with a plant list.
            """
            self.plants = plants
            self.plants_added = len(plants)
            self.total_growth = 0

        def update_growth(self, growth_amount: int) -> None:
            """
            Update the total growth counter.
            """
            self.total_growth += growth_amount

        def get_plant_type_counts(self) -> tuple:
            """
            Count different types of plants.
            """
            regular = 0
            flowering = 0
            prize = 0

            for plant in self.plants:
                if isinstance(plant, PrizeFlower):
                    prize += 1
                elif isinstance(plant, FloweringPlant):
                    flowering += 1
                else:
                    regular += 1

            return regular, flowering, prize

        def __str__(self) -> str:
            """String representation of statistics."""
            regular, flowering, prize = self.get_plant_type_counts()
            return (
                f"Plants added: {self.plants_added}, "
                f"Total growth: {self.total_growth}cm\n"
                f"Plant types: {regular} regular, {flowering} flowering, "
                f"{prize} prize flowers"
                   )

    def __init__(self, owner_name: str):
        """
        Initialize a garden manager for a specific owner.
        """
        self.owner_name = owner_name
        self.plants = []
        self.stats = GardenManager.GardenStats(self.plants)
        GardenManager.all_gardens.append(self)

    def add_plant(self, plant: Plant) -> None:
        """
        Add a plant to the garden.
        """
        self.plants.append(plant)
        self.stats = GardenManager.GardenStats(self.plants)
        print(f"Added {plant.name} to {self.owner_name}'s garden")

    def grow_all_plants(self) -> None:
        """Make all plants in the garden grow."""
        print(f"{self.owner_name} is helping all plants grow...")
        growth_count = 0
        for plant in self.plants:
            plant.grow()
            growth_count += 1
        self.stats.update_growth(growth_count)

    def calculate_garden_score(self) -> int:
        """
        Calculate a total score for the garden.
        """
        score = 0
        for plant in self.plants:
            score += int(plant.height)
            if isinstance(plant, PrizeFlower):
                score += plant.prize_points
        return score

    def print_report(self) -> None:
        """Print a detailed report of the garden."""
        print(f"\n=== {self.owner_name}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(f"- {plant}")
        print()
        print(self.stats)

    @classmethod
    def create_garden_network(cls, *owner_names: str) -> list:
        """
        Class method to create multiple gardens at once.

        This is a factory method that creates multiple GardenManager instances.
        It operates on the class itself, not on a specific instance.
        """
        gardens = []
        for name in owner_names:
            gardens.append(cls(name))
        return gardens

    @classmethod
    def get_total_gardens(cls) -> int:
        """
        Class method to get the total number of gardens managed.
        """
        return len(cls.all_gardens)

    @staticmethod
    def validate_height(height: float) -> bool:
        """
        Static method to validate if a height is reasonable.
        """
        return 0 < height < 1000


def main():
    """Demonstrate the garden analytics platform."""
    print("=== Garden Management System Demo ===\n")

    gardens = GardenManager.create_garden_network("Alice", "Bob")
    alice_garden = gardens[0]
    bob_garden = gardens[1]

    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)

    bob_garden.add_plant(Plant("Maple Tree", 90))
    bob_garden.add_plant(FloweringPlant("Tulip", 20, "pink"))

    print()
    alice_garden.grow_all_plants()
    print()
    alice_garden.print_report()

    print(f"\nHeight validation test: {GardenManager.validate_height(150)}")

    alice_score = alice_garden.calculate_garden_score()
    bob_score = bob_garden.calculate_garden_score()
    print(f"Garden scores - Alice: {alice_score}, Bob: {bob_score}")

    print(f"Total gardens managed: {GardenManager.get_total_gardens()}")


if __name__ == "__main__":
    main()
