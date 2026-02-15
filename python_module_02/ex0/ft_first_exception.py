def check_temperature(temp_str):
    """
    Validates temperature input
    """
    try:
        temperature = int(temp_str)

        if temperature < 0:
            print(f"Error: {temperature}°C is too cold for plants (min 0°C)")
            return None
        elif temperature > 40:
            print(f"Error: {temperature}°C is too hot for plants (max 40°C)")
            return None
        else:
            print(f"Temperature {temperature}°C is perfect for plants!")
            return temperature

    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return None


def test_temperature_input():
    """
    Demonstrates temperature validation with various test cases
    """
    print("=== Garden Temperature Checker ===")

    test_values = ["25", "abc", "100", "-50"]

    for temp in test_values:
        print(f"\nTesting temperature: {temp}")
        check_temperature(temp)

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
