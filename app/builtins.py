import sys
import shutil
import os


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
