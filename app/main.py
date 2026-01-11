import sys


def main():
    # 3rd Stage exmaple code (Repl loop only printing command not found)
    # sys.stdout.write("$ ")
    # command = input()
    # sys.stdout.write(f"{command}: command not found\n")
    # main()

    # Wait for user input
    valid_commands = ["exit", "echo"]
    while True:
        command_args = input("$ ").split()
        command = command_args[0]
        args = command_args[1:]
        if command is not None and command not in valid_commands:
            print(f"{command}: command not found")
        elif command == "exit":
            break
        elif command == "echo":
            print(f"{" ".join(args)}")


if __name__ == "__main__":
    main()
