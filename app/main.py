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

# My solution
def main():
    # Wait for user input
    valid_commands = ["exit", "echo", "type", "pwd", "cd"]
    while True:
        command_args = input("$ ").split()
        command = command_args[0]
        args = command_args[1:]
        if command is not None and command not in valid_commands:
            path = shutil.which(command)
            if path:
                subprocess.run([command, *args])
            else:
                print(f"{command}: command not found")
        elif command == "exit":
            break
        elif command == "echo":
            print(f"{" ".join(args)}")
        elif command == "type":
            if args[0] in valid_commands:
                print(f"{args[0]} is a shell builtin")
            # os.environ is a dictionary of environment variables
            # elif args in os.environ:
            #         print(f"{args} is {os.environ[args]}")
            # shutil.which searches for executable files in PATH
            # This is exactly what we want
            elif (path := shutil.which(args[0])) is not None and len(args) == 1:
                print(f"{args[0]} is {path}")
            else:
                print(f"{args[0]}: not found")
        elif command == "pwd":
            print(os.getcwd())
        elif command == "cd":
            # Check if the directory exists
            home = os.getenv("HOME")
            if args[0] == "~":
                os.chdir(home)
            elif os.path.isdir(args[0]):
                os.chdir(os.path.expanduser(args[0]))
            else:
                print(f"cd: /non-existing-directory: No such file or directory")
                continue



if __name__ == "__main__":
    main()
