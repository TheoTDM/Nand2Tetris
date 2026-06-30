import sys

from Parser import Parser, CommandTypes
from code_writer import CodeWriter


def main():
    path = sys.argv[1]
    parser = Parser(path)

    output_path = path[:-3] + ".asm"
    code_writer = CodeWriter(output_path)

    while parser.has_more_commands():
        parser.advance()
        if parser.current_command == "":
            continue
        command_type = parser.command_type()
        if command_type == CommandTypes.C_ARITHMETIC:
            code_writer.write_arithmetic(parser.action())

        elif command_type == CommandTypes.C_PUSH:
            code_writer.write_push_pop("push", parser.arg1(), parser.arg2())

        elif command_type == CommandTypes.C_POP:
            code_writer.write_push_pop("pop", parser.arg1(), parser.arg2())

    code_writer.close()


if __name__ == "__main__":
    main()
