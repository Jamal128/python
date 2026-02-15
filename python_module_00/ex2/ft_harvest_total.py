
def ft_harvest_total():
    """Calculate total harvest over three days"""
    day1 = int(input("Weight of day 1 harvest: "))
    day2 = int(input("Weight of day 2 harvest: "))
    day3 = int(input("Weight of day 3 harvest: "))
    total = day1 + day2 + day3
    print("Total harvest: ", total)
