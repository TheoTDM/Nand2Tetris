import re
from enum import Enum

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

    def __init__(self, filePath):
        with open(filePath, 'r') as file:
            self.jack_text = file.read()
            self.tokens = []
            self.set_read()
            file.close()
            self.current_token = ""
            self.current_type = ""
            self.token_iter_index = 0

    def remove_comments(self):
        remove_all_comments_pattern = r"(\".*?\"|\'.*?\')|(/\*.*?\*/|//[^\r\n]*$)"
        regex = re.compile(remove_all_comments_pattern, re.MULTILINE|re.DOTALL)
        def do_replace(match):
            if match.group(2) is not None:
                return "" 
            else: 
                return match.group(1) 
        return regex.sub(do_replace, self.jack_text)

    def fix_comments(self):
        string = False
        appendedString = ""
        newlist = []
        for line in self.tokens:
            if "\"" in line and string == False:
                string = True
                appendedString = line
            elif string == True and "\"" in line:
                string = False
                appendedString += " " + line
                newlist.append(appendedString)
            elif string == True:
                appendedString += " " + line
            elif line.startswith("-") and len(line) > 1:
                newlist.append("-")
                newlist.append(line[1:])
            else:
                newlist.append(line)
        return newlist

    def remove_spaces(self):
        newlist = (item.strip() if hasattr(item, 'strip') else item for item in self.tokens)
        return [item for item in newlist if item != '']

    def set_read(self):
        self.jack_text = self.remove_comments()
        self.tokens = re.split('([(;})\[\]~{.,-])| ', self.jack_text)
        self.tokens = self.remove_spaces()
        self.tokens = list(filter(None, self.tokens)) #Removes any null elements in the list
        self.tokens = self.fix_comments()

    def hasMoreTokens(self):
        return (self.token_iter_index) < len(self.tokens)

    def advance(self):
        self.current_token = self.tokens[self.token_iter_index]
        self.token_iter_index += 1
        self.current_type = self.tokenType()

        type_to_method = {
            "KEYWORD": self.keyword,
            "SYMBOL": self.symbol,
            "IDENTIFIER": self.identifier,
            "INT_CONST": self.int_val,
            "STRING_CONST": self.string_val
        }

        if self.current_type in type_to_method:
            self.current_token = type_to_method[self.current_type]()

    # def tokenType(self):
    #     if re.match("[a-zA-Z_]", self.current_token):
    #         keywords = {"class", "constructor", "function", "method", "field","static",
    #                     "var","int", "char", "boolean", "void", "true", "false",
    #                     "null", "this", "let", "do", "if", "else", "while", "return"}
    #         if self.current_token in keywords:
    #             return "KEYWORD"
    #         else:
    #             return "IDENTIFIER"
    #     elif self.current_token.isnumeric():
    #         return "INT_CONST"

    #     elif self.current_token.startswith("\"") and  self.current_token.endswith("\""):
    #         return  "STRING_CONST"

    #     elif re.match("\W", self.current_token):
    #         return "SYMBOL"
    #     else:
    #         print("Invalid token: " + self.current_token)

    def tokenType(self):
        if re.match("[a-zA-Z_]", self.current_token):
            if self.current_token in DICT_KEYWORD_TYPES:
                return "KEYWORD"  
            else:
                return "IDENTIFIER"

        elif self.current_token.isnumeric():
            return "INT_CONST" 

        elif self.current_token.startswith("\"") and self.current_token.endswith("\""):
            return "STRING_CONST" 
        
        elif self.current_token in DICT_SYMBOL_TRASLATION or re.match("\W", self.current_token):
            return "SYMBOL" 

        else:
            raise ValueError(f"Invalid token: {self.current_token}")
    
    def keyword(self):
        return self.current_token

    def symbol(self):
        return self.current_token

    def identifier(self):
        return  self.current_token

    def int_val(self):
        return self.current_token

    def string_val(self):
        return self.current_token.strip("\"")
