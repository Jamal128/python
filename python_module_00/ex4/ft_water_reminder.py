
def ft_water_reminder():
    """Remind to water plants if more than 2 days have"""
    """passed since last watering"""
    days = int(input("Days since last watering: "))
    if days > 2:
        print("Water the plants!!!")
    else:
        print("Plants are fine")
