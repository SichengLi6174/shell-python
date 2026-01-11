import sys


def main():
    # 3rd Stage exmaple code (Repl loop only printing command not found)
    # sys.stdout.write("$ ")
    # command = input()
    # sys.stdout.write(f"{command}: command not found\n")
    # main()

    # Wait for user input
    while True:
        command = input("$ ")
        if command == "exit":
            break
        print(f"{command}: command not found")


if __name__ == "__main__":
    main()
