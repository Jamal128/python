import math

def ft_coordinate_system():
    print("=== Game Coordinate System ===\n")
    origin = (0, 0, 0)
    position = (10, 20, 5)
    print(f"Position created: {position}")
    x1, y1, z1 = origin
    x2, y2, z2 = position
    Distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance between {origin} and {position}: {Distance:.2f}")

    string = "3,4,0"
    print(f"\nParsing coordinates: {string}")
    try:
        coordinates = string.split(",")
        if len(coordinates) != 3:
            raise ValueError("Coordinates must have 3 values")
        x3, y3, z3 = int(coordinates[0]), int(coordinates[1]), int(coordinates[2])
        parsed_position = (x3, y3, z3)
        print(f"Parsed position: {parsed_position}")
        Distance2 = math.sqrt((x3-x1)**2 + (y3-y1)**2 + (z3-z1)**2)
        print(
            f"Distance between {origin} and "
            f"{parsed_position}: {Distance2}\n"
        )
    except ValueError as e:
        print("Error parsing coordinates: ", e)
        print(f"Error details - Type: {type(e)}, Args: {e.args}")

    invalid_string = "abc,def,ghi"
    print(f'Parsing invalid coordinates: "{invalid_string}"')

    try:
        parts = invalid_string.split(",")

        if len(parts) != 3:
            raise ValueError("Coordinates must have exactly 3 values")

        x4, y4, z4 = int(parts[0]), int(parts[1]), int(parts[2])
        invalid_position = (x4, y4, z4)

    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {type(e)}, Args: {e.args}\n")

    print("Unpacking demonstration:")
    x, y, z = (3, 4, 0)
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")

if __name__ == "__main__":
    ft_coordinate_system()