import sys
import os
from Parser import Parser, CommandTypes
from code_writer import CodeWriter

def pars(file_path, code_writer):
    code_writer.set_file_name(file_path)
    parser = Parser(file_path)
    
    while parser.has_more_commands():
        parser.advance()
        if parser.current_command == "":
            continue
        command_type = parser.command_type()
        print(command_type)
        print(type(command_type))
        if command_type == CommandTypes.C_ARITHMETIC:
            code_writer.write_arithmetic(parser.action())

        elif command_type == CommandTypes.C_PUSH:
            code_writer.write_push_pop("push", parser.arg1(), parser.arg2())
            
        elif command_type == CommandTypes.C_POP:
            code_writer.write_push_pop("pop", parser.arg1(), parser.arg2())
        
        elif command_type == CommandTypes.C_LABEL:
            code_writer.write_branches("label", parser.arg1())
        
        elif command_type == CommandTypes.C_IF:
            code_writer.write_branches("if-goto", parser.arg1())
            
        elif command_type == CommandTypes.C_GOTO:
            code_writer.write_branches("goto", parser.arg1())
            
        elif command_type == CommandTypes.C_CALL:
            code_writer.write_functions(command="call", arg1=parser.arg1(), arg2=parser.arg2())
        
        elif command_type == CommandTypes.C_FUNCTION:
            code_writer.write_functions(command="function", arg1=parser.arg1(), arg2=parser.arg2())
        
        elif command_type == CommandTypes.C_RETURN:
            code_writer.write_functions(command="return")


def main():
    path = sys.argv[1]

    if os.path.isdir(path):
        code_writer = CodeWriter(path + ".asm")
        code_writer._write_list_as_asm(code_writer.bootstrap_translation())
        for file_name in os.listdir(path):
            full_path = os.path.join(path, file_name)
            if os.path.isfile(full_path) and file_name.endswith(".vm"):
                pars(full_path, code_writer)
    else:
        output_path = path[:-3] + ".asm"
        code_writer = CodeWriter(output_path)
        pars(path, code_writer)
    
    code_writer.close()


if __name__ == "__main__":
    main()
