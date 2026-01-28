import os
import shutil
import subprocess
import sys
import shlex

# def main():
#     # Wait for user input
#     valid_commands = ["exit", "echo", "type", "pwd", "cd"]
#     while True:
#         command_args = input("$ ").split()
#         command = command_args[0]
#         args = command_args[1:]
#         if command is not None and command not in valid_commands:
#             path = shutil.which(command)
#             if path:
#                 subprocess.run([command, *args])
#             else:
#                 print(f"{command}: command not found")
#         elif command == "exit":
#             break
#         elif command == "echo":
#             print(f"{" ".join(args)}")
#         elif command == "type":
#             if args[0] in valid_commands:
#                 print(f"{args[0]} is a shell builtin")
#             # os.environ is a dictionary of environment variables
#             # elif args in os.environ:
#             #         print(f"{args} is {os.environ[args]}")
#             # shutil.which searches for executable files in PATH
#             # This is exactly what we want
#             elif (path := shutil.which(args[0])) is not None and len(args) == 1:
#                 print(f"{args[0]} is {path}")
#             else:
#                 print(f"{args[0]}: not found")
#         elif command == "pwd":
#             print(os.getcwd())
#         elif command == "cd":
#             if not args:
#                 continue
#             next_dir = args[0]
#             next_dir.replace("~", os.getenv("HOME"))
#             # Check if the directory exists
#             if os.path.isdir(next_dir):
#                 os.chdir(next_dir)
#             else:
#                 print(f"cd: /non-existing-directory: No such file or directory")


def cmd_exit(args):
    sys.exit(0)


def cmd_echo(args):
    print(" ".join(args))


def cmd_type(args):
    if not args:
        return
    command = args[0]
    if command in builtin_commands:
        print(f"{command} is a shell builtin")
        return
    result = shutil.which(command)
    if result is not None:
        print(f"{command} is {result}")
    else:
        print(f"{command}: not found")


def cmd_pwd(args):
    print(os.getcwd())


def cmd_cd(args):
    if not args:
        return
    next_dir = args[0]
    next_dir = next_dir.replace("~", os.getenv("HOME"))
    if os.path.isdir(next_dir):
        os.chdir(next_dir)
    else:
        print(f"cd: {next_dir}: No such file or directory")


builtin_commands = {
    "exit": cmd_exit,
    "echo": cmd_echo,
    "type": cmd_type,
    "pwd": cmd_pwd,
    "cd": cmd_cd,
}

def main():
    while True:
        raw = input("$ ")
        command_args = shlex.split(raw)
        command = command_args[0]
        args = command_args[1:]
        if command in builtin_commands:
            builtin_commands[command](args)
        elif command is not None and shutil.which(command) is not None:
            subprocess.run([command, *args])
        else:
            print(f"{command}: command not found")


if __name__ == "__main__":
    main()
