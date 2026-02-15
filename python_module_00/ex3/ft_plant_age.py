
def ft_plant_age():
    """Determine if plant is ready to harvest based on age"""
    plant_age = int(input("Enter the plant age in days: "))
    if plant_age <= 60:
        print("plant needs to grow more")
    else:
        print("plant is ready to harvest")
