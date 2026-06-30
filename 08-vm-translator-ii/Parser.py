from enum import Enum
import re


class CommandTypes(Enum):
    C_ARITHMETIC = 1
    C_PUSH = 2
    C_POP = 3
    C_LABEL = 4
    C_GOTO = 5
    C_IF = 6
    C_FUNCTION = 7
    C_RETURN = 8
    C_CALL = 9
    


class Parser:

    def __init__(self, path):
        self.input_file = open(path, "r")
        self.current_command = None

    @property
    def command_as_list(self):
        return re.split(r"\s+", self.current_command)

    def has_more_commands(self) -> bool:
        """
        Checks if we have more comments to read
        """
        cur_pos = self.input_file.tell()
        has_more_commands = bool(self.input_file.readline())
        self.input_file.seek(cur_pos)
        return has_more_commands

    def advance(self) -> None:
        """
        ignores empty lines and lines of comments
        """
        self.current_command = self.input_file.readline().split("//")[0]
        self.current_command = self.current_command.strip()
        self.current_command = self.current_command.replace("\n", "")
        print(self.current_command)

    def command_type(self) -> CommandTypes:
        """
        checks command type
        """
        dict_command_types = {
            "add": CommandTypes.C_ARITHMETIC,
            "sub": CommandTypes.C_ARITHMETIC,
            "neg": CommandTypes.C_ARITHMETIC,
            "or": CommandTypes.C_ARITHMETIC,
            "and": CommandTypes.C_ARITHMETIC,
            "not": CommandTypes.C_ARITHMETIC,
            "lt": CommandTypes.C_ARITHMETIC,
            "gt": CommandTypes.C_ARITHMETIC,
            "eq": CommandTypes.C_ARITHMETIC,
            "push": CommandTypes.C_PUSH,
            "pop": CommandTypes.C_POP,
            "label": CommandTypes.C_LABEL,
            "goto": CommandTypes.C_GOTO,
            "if-goto": CommandTypes.C_IF,
            "function": CommandTypes.C_FUNCTION,
            "return": CommandTypes.C_RETURN,
            "call": CommandTypes.C_CALL,
        }
        return dict_command_types[self.command_as_list[0]]

    def arg1(self) -> str:
        """
        takes the first argument from the command
        """
        command_list = self.current_command.split()
        if len(command_list) == 1:
            return command_list[0]
        return command_list[1]

    def arg2(self) -> int:
        """
        takes the second argument from the command
        """
        return int(self.command_as_list[-1])

    def action(self) -> str:
        """
        takes the command push or pop
        """
        return self.command_as_list[0]
