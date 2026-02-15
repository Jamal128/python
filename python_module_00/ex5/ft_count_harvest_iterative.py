
def ft_count_harvest_iterative():
    """Count down the days until harvest"""
    days = int(input("Days until harvest: "))
    i = 1
    while days >= i:
        print("Day ", i)
        i += 1
    print("Harvest time!")
