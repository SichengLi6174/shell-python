import os
import shutil
import subprocess

# This seems like a good solution from example codes
# import sys

# BUILTINS = {
#     "type": lambda x: print(
#         f"{x} is a shell builtin" if x in BUILTINS else f"{x}: not found"
#     ),
#     "exit": lambda code=0, *_: sys.exit(int(code)),
#     "echo": lambda *args: print(" ".join(args)),
# }
#
#
# def main():
#     while True:
#         sys.stdout.write("$ ")
#         sys.stdout.flush()
#
#         usr_input = input().split()
#         cmd = usr_input[0]
#         args = usr_input[1:]
#         if cmd in BUILTINS:
#             BUILTINS[cmd](*args)
#         else:
#             print(f"{cmd}: command not found")

# Not a fan of elifs tho
def main():
    # Wait for user input
    valid_commands = ["exit", "echo", "type"]
    while True:
        command_args = input("$ ").split()
        command = command_args[0]
        args = command_args[1:]
        if len(args) == 1:
            args = args[0]
        if command is not None and command not in valid_commands:
            path = shutil.which(command)
            if path:
                subprocess.run([path, *args])
            print(f"{command}: command not found")
        elif command == "exit":
            break
        elif command == "echo":
            print(f"{" ".join(args)}")
        elif command == "type":
            if args in valid_commands:
                print(f"{args} is a shell builtin")
            # os.environ is a dictionary of environment variables
            # elif args in os.environ:
            #         print(f"{args} is {os.environ[args]}")
            # shutil.which searches for executable files in PATH
            # This is exactly what we want
            elif (path := shutil.which(args)) is not None:
                print(f"{args} is {path}")
            else:
                print(f"{args}: not found")



if __name__ == "__main__":
    main()
