
def ft_count_harvest_recursive():
    """Count down the days until harvest using recursion"""
    days = int(input("Days until harvest: "))

    def recursive_helper(i):
        if i > days:
            print("Harvest time!")
            return
        print(f"Day {i}")
        recursive_helper(i + 1)

    recursive_helper(1)
