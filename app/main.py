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
        command = input("$ ")
        command_args = command.split()
        if command is not None and command_args[0] not in valid_commands:
            print(f"{command}: command not found")
        elif command == "exit":
            break
        elif command_args[0] == "echo":
            print(f"{" ".join(command_args[1:])}")


if __name__ == "__main__":
    main()
