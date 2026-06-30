import sys
from JackTokenizer import JackTokenizer, TokenTypes, KeywordTypes
from CompilationEngine import CompilationEngine
from io import StringIO
import os
from os import listdir

def get_tokenized_file(path):
    xml_writer = JackTokenizer(path)
    tokenized_file = StringIO()
    tokenized_file.write("<tokens>" + "\n")   #begining of file
    while(xml_writer.hasMoreTokens()):
        new_line = ""
        xml_writer.advance()
        if xml_writer.current_type == TokenTypes.KEYWORD:
            new_line = xml_writer.keyword()
        elif xml_writer.current_type == TokenTypes.SYMBOL:
            new_line = xml_writer.symbol()
        elif xml_writer.current_type == TokenTypes.IDENTIFIER:
            new_line = xml_writer.identifier()
        elif xml_writer.current_type == TokenTypes.INT_CONST:
            new_line = xml_writer.int_val()
        elif xml_writer.current_type == TokenTypes.STRING_CONST:
            new_line = xml_writer.string_val()
        tokenized_file.write(new_line + "\n")
    tokenized_file.write("</tokens>" + "\n")
    tokenized_file.seek(0)
    return tokenized_file



class Main:
        
    def main():
        path = sys.argv[1]
        # handles dir
        if os.path.isdir(path):
            for file in listdir(path):
                if file.endswith(".jack"):
                    jack_file_path = os.path.join(path, file)
                    tokenized_file = get_tokenized_file(jack_file_path)
                    with open(jack_file_path[:-4] + "xml", "w") as xml_file:
                        compilation_engine = CompilationEngine(tokenized_file, xml_file)
                        compilation_engine.compile_class()
                    xml_file.close()
        # handles
        else:
            tokenized_file = get_tokenized_file(path)
            with open(path[:-4] + "xml", "w") as xml_file:
                compilation_engine = CompilationEngine(tokenized_file, xml_file)
                compilation_engine.compile_class()
            xml_file.close()
    
        
    if __name__ == "__main__":
        main()