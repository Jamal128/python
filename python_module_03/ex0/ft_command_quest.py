import sys

def main():

    argv = sys.argv
    argc = len(sys.argv)

    print("=== Command Quest ===")
    if argc == 1:
        print("No arguments provided!")
        print(f"Program name: {argv[0]}")
        print(f"Total arguments: {argc}")
        return
    
    print(f"Program name: {argv[0]}")
    print(f"Arguments received: {argc - 1}")

    for index, args in enumerate(argv[1:], start=1):
        print(f"Argument {index}: {args}")
    print(f"Total arguments: {argc}")

if __name__ == "__main__":
    main()
