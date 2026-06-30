from enum import Enum
import re


class TokenTypes(Enum):
    KEYWORD = 1
    SYMBOL = 2
    IDENTIFIER = 3
    INT_CONST = 4
    STRING_CONST = 5
 
class KeywordTypes(Enum):
    CLASS = 1
    METHOD = 2
    FUNCTION = 3
    CONSTRUCTOR = 4
    INT = 5
    BOOLEAN = 6
    CHAR = 7
    VOID = 8
    VAR = 9
    STATIC = 10
    FIELD = 11
    LET = 12
    DO = 13
    IF = 14
    ELSE = 15
    WHILE = 16
    RETURN = 17
    TRUE = 18
    FALSE = 19
    NULL = 20
    THIS = 21

DICT_SYMBOL_TRASLATION = {"<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;"}
    
DICT_TOKEN_TYPE = {
            "KEYWORD": TokenTypes.KEYWORD,
            "SYMBOL": TokenTypes.SYMBOL,
            "IDENTIFIER": TokenTypes.IDENTIFIER,
            "INTEGER": TokenTypes.INT_CONST,
            "STRING": TokenTypes.STRING_CONST,
        }
    
DICT_KEYWORD_TYPES = {
            "class": KeywordTypes.CLASS,
            "constructor": KeywordTypes.CONSTRUCTOR,
            "function": KeywordTypes.FUNCTION,
            "method": KeywordTypes.METHOD,
            "field": KeywordTypes.FIELD,
            "static": KeywordTypes.STATIC,
            "var": KeywordTypes.VAR,
            "int": KeywordTypes.INT,
            "char": KeywordTypes.CHAR,
            "boolean": KeywordTypes.BOOLEAN,
            "void": KeywordTypes.VOID,
            "true": KeywordTypes.TRUE,
            "false": KeywordTypes.FALSE,
            "null": KeywordTypes.NULL,
            "this": KeywordTypes.THIS,
            "let": KeywordTypes.LET,
            "do": KeywordTypes.DO,
            "if": KeywordTypes.IF,
            "else": KeywordTypes.ELSE,
            "while": KeywordTypes.WHILE,
            "return": KeywordTypes.RETURN,
        }    

KEYWORD_REGEX = "|".join(DICT_KEYWORD_TYPES.keys())
SYMBOL = ['{', '}', '(', ')', '[', ']', '.', ',', ';', '+', '-', '*', '/', '&', '|', '<', '>', '=', '~']
SYMBOL_REGEX = "[" + re.escape("|".join(SYMBOL)) + "]"
IDENTIFIER_REGEX = r"\w+"
INTEGER_CONSTANT_REGEX = r"\d+"
STRING_CONSTANT_REGEX = r"\"[^\"]*\""
REGEX = re.compile(f"{KEYWORD_REGEX}|{INTEGER_CONSTANT_REGEX}|{STRING_CONSTANT_REGEX}|{SYMBOL_REGEX}|{IDENTIFIER_REGEX}")


class JackTokenizer:
    # recives a file
    def __init__(self, input_path):
        with open (input_path, 'r') as input_file:
            self.jack_text = input_file.read()
            self.jack_text = self.remove_comments()
            self.tokens = re.findall(REGEX, self.jack_text)
            self.token_iter_index = 0
            self.current_token = None
            self.current_type = None
            
    def remove_comments(self):
        remove_line_comments = re.sub(r"(\/\/.*\n)|(\/\*.*?\*\/)", "\n", self.jack_text)
        remove_multi_line_comments = re.sub(r"\/\*\*(.|\n)*\*\/", "\n", remove_line_comments)
        return remove_multi_line_comments
        
    
    def hasMoreTokens(self):
        return self.token_iter_index < len(self.tokens)

    def advance(self):
        if self.hasMoreTokens():
            self.current_token = self.tokens[self.token_iter_index]
            self.token_iter_index += 1
            self.current_type = self.tokenType()
        
    def tokenType(self):
        patterns = {
            "SYMBOL": SYMBOL_REGEX,
            "INTEGER": INTEGER_CONSTANT_REGEX,
            "STRING": STRING_CONSTANT_REGEX,
            "KEYWORD": KEYWORD_REGEX,
            "IDENTIFIER": IDENTIFIER_REGEX
        }
        for name, pattern in patterns.items():
            matches = re.match(pattern, self.current_token)
            if matches != None:
                return DICT_TOKEN_TYPE[name]
        return None
            
    def keyword(self):
        return f"<keyword> {self.current_token} </keyword>"

    def symbol(self):
        token_translate = self.current_token
        try: 
            token_translate = DICT_SYMBOL_TRASLATION[self.current_token]
        finally:
            return f"<symbol> {token_translate} </symbol>"

    def identifier(self):
        return f"<identifier> {self.current_token} </identifier>"

    def int_val(self):
        return f"<integerConstant> {self.current_token} </integerConstant>"

    def string_val(self):
        return f"<stringConstant> {self.current_token[1:-1]} </stringConstant>"
    