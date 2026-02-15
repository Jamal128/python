def garden_operation():
    print("Testing ValueError...")
    try:
        int("abc")
    except ValueError as error:
        print("Caught ValueError:", error)

    print("\nTesting ZeroDivisionError...")
    try:
        10 / 0
    except ZeroDivisionError as error:
        print("Caught ZeroDivisionError:", error)

    print("\nTesting FileNotFoundError...")
    try:
        open("missing.txt", "r")
    except FileNotFoundError as error:
        print("Caught FileNotFoundError:", error)

    print("\nTesting KeyError...")
    try:
        garden_list = {"cactus": "greeen", "rose": "red"}
        print(garden_list["missing_plant"])
    except KeyError as error:
        print("Caught KeyError:", error)


def test_error_types():

    print("=== Garden Error Types Demo ===")
    print()
    garden_operation()

    print("\nTesting multiple errors together...")
    try:
        int("number")
        5 / 0
    except (ValueError, ZeroDivisionError):
        print("Caught an error, but program continues!")

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
