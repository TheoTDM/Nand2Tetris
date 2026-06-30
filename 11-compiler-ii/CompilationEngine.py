import JackTokenizer
import SymbolTable
import VMWriter
import re
import sys
from functools import partial

TYPES = ["int", "boolean", "char", "void"]
KIND = ["static", "field", "arg", "var"]
CATEGORY = ["constructor", "function", "method", "void", "class"]
DICT_OPERATOR = {
            "+" : "add",
            "-" : "sub",
            "=" : "eq",
            ">" : "gt",
            "<" : "lt",
            "&" : "and",
            "|" : "or",
        }
TERM_KIND_DICT = {
            "ARG"   : "argument",
            "VAR"   : "local",
            "STATIC": "static",
            "FIELD" : "this"
        }


class CompilationEngine:
   

    def __init__(self, jack_file_path, vm_file_path):
        """
        Initializes a new CompilationEngine object.

        Args:
            jack_file_path (str): The path to the input .jack file.
            vm_file_path (str): The path to the output .vm file.
        """
        self.tokenizer = JackTokenizer.JackTokenizer(jack_file_path)             
        self.symbolTable = SymbolTable.SymbolTable()                           
        self.writer = VMWriter.VMWriter(vm_file_path + ".vm")
        self.terms = []
        self.while_counter = 0
        self.while_list = []
        self.if_counter = 0
        self.if_list = []
        #run the compiler
        self.compile_class()    
    
    
    def check_token(self, string):
        """
        Checks if the current token matches the given string. If it does, advances to the next token.
        If it doesn't, raises a syntax error.

        Args:
            string (str or set): The string or set of strings to compare the current token against.
        """
        if self.tokenizer.current_token in string:
            self.tokenizer.advance()
        else:
            self.syntaxError(string, self.tokenizer.current_token)


    def check_identifier(self, type, category):
        """
        Checks if the current token is an identifier and performs appropriate actions based on the category.

        Args:
            type (str): The type of the identifier.
            category (str): The category of the identifier.
        """
        if self.tokenizer.current_type == "IDENTIFIER":
            if category in CATEGORY:  
                if type != "used":
                    type = "defined"
                self.tokenizer.advance()
            elif category in KIND:
                if self.symbolTable.kindOf(self.tokenizer.current_token) is None:
                    self.symbolTable.define(self.tokenizer.current_token, type, category.upper())
                    type = "defined"
                else:
                    type = "used"
                self.tokenizer.advance()
        else:
            self.syntaxError("Function or Varible", self.tokenizer.current_type)
            
    def push_term(self, term):
        """
        pushes term.
        """
        if term == "this":
            self.writer.write_push("pointer", 0)
        elif self.symbolTable.kindOf(term) is not None:
            self.writer.write_push(TERM_KIND_DICT[self.symbolTable.kindOf(term)], self.symbolTable.indexOf(term))
        elif term.isdigit():
            self.writer.write_push("constant", term)
        elif term == "true":
            self.writer.write_push("constant", 1)
            self.writer.write_arithmetic("neg")
        elif term ==  "false" or term == "null":
            self.writer.write_push("constant", 0)
        elif "[" in term:                                                      
            noIndexList = []
            for char in term:
                nestCounter = 0
                if char == "[":
                    nestCounter += 1
                elif char == "]":
                    nestCounter -= 1
                if nestCounter == 0:
                    noIndexList.append(char)
            noIndex = "".join(noIndexList)
            if " " not in noIndex:
                array = term.split("[")[0]
                self.writer.write_push(TERM_KIND_DICT[self.symbolTable.kindOf(array)], self.symbolTable.indexOf(array))
                index = re.search('\[(.*)\]', term)
                self.push_term(index.group(1))
                self.writer.write_arithmetic("add")
                self.writer.write_pop("pointer", 0)
                self.writer.write_push("this", 0)    

    def compile_class(self):
        """
        Compiles a complete class.
        """
        self.tokenizer.advance()
        self.check_token("class")
        self.className = self.tokenizer.current_token
        self.check_identifier("defined", "class")
        self.check_token("{")
        while self.tokenizer.current_token not in {"}", "constructor", "function", "method", "void"}: 
            self.compile_class_var_dec()
        while self.tokenizer.current_token != "}":
            self.compile_subroutine_header()
        self.writer.close()

    def compile_class_var_dec(self):
        """
        Compiles a class variable declaration.
        """
        category = self.tokenizer.current_token
        self.check_token({"field", "static"})
        type = self.tokenizer.current_token
        self.compile_var_type()
        self.check_identifier(type, category)
        while self.tokenizer.current_token != ";":
            self.check_token(",")
            self.check_identifier(type, category)
        self.check_token(";")

    def compile_subroutine_header(self):
        """
        Compiles a subroutine header.
        """
        self.symbolTable.startSubroutine()
        self.subroutineCategory = self.tokenizer.current_token
        if self.subroutineCategory == "method":
            self.symbolTable.define("this", self.className, "ARG")
        self.check_token({"constructor", "function", "method", "void"})
        self.subroutineReturnType = self.tokenizer.current_token
        self.compile_var_type()
        self.subroutineName = self.tokenizer.current_token
        self.check_identifier(self.subroutineReturnType, self.subroutineCategory)
        self.check_token("(")
        self.compile_parameter_list()
        self.check_token(")")
        self.compile_subroutine_body()

    def compile_subroutine_body(self):
        """
        Compiles a subroutine body.
        """
        self.check_token("{")
        nLocals = 0
        while self.tokenizer.current_token not in {"let", "if", "while", "do", "return"}:
            nLocals += self.compile_var_dec()
        self.writer.write_function(self.className + "." + self.subroutineName, nLocals)
        if self.subroutineCategory == "method":
            self.writer.write_push("argument", 0)
            self.writer.write_pop("pointer", 0)
        elif self.subroutineCategory == "constructor":
            self.push_term(str(self.symbolTable.varCount("FIELD")))
            self.writer.write_call("Memory.alloc", 1)
            self.writer.write_pop("pointer", 0)
        self.compile_statements()
        self.check_token("}")

    def compile_parameter_list(self):
        """
        Compiles a parameter list.
        """
        if self.tokenizer.current_token != ")":
            type = self.tokenizer.current_token
            if self.tokenizer.current_type == "IDENTIFIER":
                self.tokenizer.advance()
            else:
                self.check_token(TYPES)
            self.check_identifier(type, "arg")
            while self.tokenizer.current_token != ")":
                self.check_token(",")
                type = self.tokenizer.current_token
                self.tokenizer.advance()
                self.check_identifier(type, "arg")

    def compile_var_dec(self):
        """
        Compiles a variable declaration.
        """
        self.check_token("var")
        type = self.tokenizer.current_token
        self.compile_var_type()
        self.check_identifier(type, "var")
        nVars = 1
        while self.tokenizer.current_token != (";"):
            self.check_token(",")
            self.check_identifier(type, "var")
            nVars += 1
        self.check_token(";")
        return nVars

    def compile_var_type(self):
        """
        Compiles a variable type.
        """
        if self.tokenizer.current_type == "IDENTIFIER":
            #self.writeXml()
            self.tokenizer.advance()
        else:
            self.check_token(TYPES)

    def compile_statements(self):
        """
        Compiles a sequence of statements.
        """
        statementPrefixes = {
            "let"       : self.compile_let,
            "do"        : self.compile_do,
            "if"        : self.compile_if,
            "while"     : self.compile_while,
            "return"    : self.compile_return
        }
        while self.tokenizer.current_token != "}":
            if self.tokenizer.current_token in statementPrefixes:
                statementPrefixes[self.tokenizer.current_token]()
            else:
                self.syntaxError("One of (let, do, if, while, return)", self.tokenizer.current_token)

    def compile_do(self):
        """
        Compiles a do statement.
        """
        self.check_token("do")
        self.compile_expression()
        self.writer.write_pop("temp", 0)
        self.check_token(";")

    def compile_let(self):
        """
        Compiles a let statement.
        """
        termKindDict = {
            "ARG"   : "argument",
            "VAR"   : "local",
            "STATIC": "static",
            "FIELD" : "this"
        }

        self.check_token("let")
        varName = self.tokenizer.current_token
        self.check_identifier("var", "var")
        arrayFlag = False
        if self.tokenizer.current_token == "[":                               
            arrayFlag = True
            self.check_token("[")
            self.compile_expression()
            self.check_token("]")
            self.writer.write_push(termKindDict[self.symbolTable.kindOf(varName)], self.symbolTable.indexOf(varName))
            index = self.terms.pop()
            self.push_term(index)
            self.writer.write_arithmetic("add")
        self.check_token("=")
        self.compile_expression()
        if self.terms:                                                          
            self.push_term(self.terms.pop())
        if arrayFlag:
            arrayFlag = False
            self.writer.write_pop("temp", 0)                                                         
            self.writer.write_pop("pointer", 0)
            self.writer.write_push("temp", 0)
            self.writer.write_pop("this", 0)
        elif self.symbolTable.kindOf(varName) is not None:                    
            self.writer.write_pop(termKindDict[self.symbolTable.kindOf(varName)], self.symbolTable.indexOf(varName))
        self.check_token(";")

    def compile_while(self):
        """
        Compiles a while statement.
        """
        self.writer.write_label("WHILE_EXP" + str(self.while_counter))
        self.while_list.append(self.while_counter)
        self.while_counter += 1
        self.check_token("while")
        self.check_token("(")
        self.compile_expression()
        if self.terms:
            self.push_term(self.terms.pop())
        self.writer.write_arithmetic("not")
        self.writer.write_if("WHILE_END" + str(self.while_list[-1]))
        self.check_token(")")
        self.check_token("{")
        self.compile_statements()
        self.check_token("}")
        self.writer.write_goto("WHILE_EXP" + str(self.while_list[-1]))
        self.writer.write_label("WHILE_END" + str(self.while_list.pop()))

    def compile_return(self):
        """
        Compiles a return statement.
        """
        self.check_token("return")
        if self.tokenizer.current_token != ";":
            self.compile_expression()
            self.push_term(self.terms.pop())
        else:
            self.push_term("0")
        self.check_token(";")
        self.writer.write_return()

    def compile_if(self):
        """
        Compiles an if statement.
        """
        self.if_list.append(self.if_counter)
        self.if_counter += 1
        self.check_token("if")
        self.check_token("(")
        self.compile_expression()
        if self.terms:
            self.push_term(self.terms.pop())
        self.writer.write_arithmetic("not")
        self.writer.write_if("IF_TRUE" + str(self.if_list[-1]))
        self.check_token(")")
        self.check_token("{")
        self.compile_statements()
        self.check_token("}")
        self.writer.write_goto("IF_FALSE" + str(self.if_list[-1]))
        self.writer.write_label("IF_TRUE" + str(self.if_list[-1]))
        if self.tokenizer.current_token == "else":
            self.check_token("else")
            self.check_token("{")
            self.compile_statements()
            self.check_token("}")
        self.writer.write_label("IF_FALSE" + str(self.if_list.pop()))

    def compile_expression(self):
        """
        Compiles an expression.
        """
        self.compile_term()
        while self.tokenizer.current_token not in {"]", ")", ";", ",", "("}:
            operator = self.tokenizer.current_token
            self.check_token({"+", "-", "*", "/", "&", "|", ">", "<", "="})
            self.compile_term()
            self.compile_operator(operator)

    def compile_operator(self, operator):
        """
        Compiles an operator.
        """
        term2 = self.terms.pop()
        term1 = self.terms.pop()
        if operator in {"+", "-", "*", "/"} and term1.isdigit() and term2.isdigit():
            self.terms.append(str(eval(term1 + operator + term2)))
            return
        self.push_term(term1)
        if "[" in term2:
            termKindDict = {
                "ARG"   : "argument",
                "VAR"   : "local",
                "STATIC": "static",
                "FIELD" : "this"
            }
            noIndex = re.sub(r'\[.*\]', '', term2)
            if " " not in noIndex:
                self.writer.write_pop("temp", 0)
                array = term2.split("[")[0]
                self.writer.write_push(termKindDict[self.symbolTable.kindOf(array)], self.symbolTable.indexOf(array))
                index = re.search('\[(.*)\]', term2)
                self.push_term(index.group(1))
                self.writer.write_arithmetic("add")
                self.writer.write_pop("pointer", 0)
                self.writer.write_push("temp", 0)
                self.writer.write_push("this", 0)

        else:
            self.push_term(term2)
        self.terms.append(" ".join((term1, operator, term2)))
        if operator == "*":
            self.writer.write_call("Math.multiply", 2)
        elif operator == "/":
            self.writer.write_call("Math.divide", 2)
        else:
            self.writer.write_arithmetic(DICT_OPERATOR[operator])

    def compile_term(self):
        """
        Compiles a term.
        """
        invalidKeywords = {"class", "constructor", "function", "method", "field",
                           "static","var","int", "char", "boolean", "void",
                           "let", "do", "if", "else", "while", "return"}
        if self.tokenizer.current_type == "IDENTIFIER":                     
            varName = self.tokenizer.current_token
            if self.symbolTable.kindOf(varName) is not None:                   
                self.check_identifier("used", "var")
                if self.tokenizer.current_token == ".":                          
                    self.compile_subroutine_call(varName)
                elif self.tokenizer.current_token == "[":                        
                    self.check_token("[")
                    self.compile_expression()
                    self.check_token("]")
                    self.terms.append(varName + "[" + str(self.terms.pop()) + "]")
                else:                                                           
                    self.terms.append(varName)
            else:                                                               
                self.check_identifier("used", "function")
                self.terms.append(self.className + "." + varName)
                self.compile_subroutine_call(varName)
        elif self.tokenizer.current_token in {"-", "~"}:                      
            operator = self.tokenizer.current_token
            self.check_token({"-", "~"})
            self.compile_expression()
            term = self.terms.pop()
            self.push_term(term)
            if operator == "-":                                                 
                self.writer.write_arithmetic("neg")
                if term.isdigit():
                    self.terms.append(str(int(term) * -1))                      
                else:
                    self.terms.append("-" + term)
            else:
                self.writer.write_arithmetic("not")
                if term.isdigit():
                    self.terms.append(str(~int(term)))
                else:
                    self.terms.append("~" + term)
        elif self.tokenizer.current_token == "(":                               
            self.check_token("(")
            self.compile_expression()
            self.check_token(")")
        elif self.tokenizer.current_type == "STRING_CONST":
            string = self.tokenizer.current_token.replace("\"", "")
            self.push_term(str(len(string)))
            self.writer.write_call("String.new", 1)
            for char in string:
                self.push_term(str(ord(char)))
                self.writer.write_call("String.appendChar", 2)
            self.terms.append(self.tokenizer.current_token)
            self.tokenizer.advance()

        elif self.tokenizer.current_token not in invalidKeywords:                
            self.terms.append(self.tokenizer.current_token)
            self.tokenizer.advance()
        else:
            self.syntaxError("One of (true, false, null, this)", self.tokenizer.current_token)

    def compile_subroutine_call(self, name):
        """
        Compiles a subroutine call.
        """
        nArgs = 0
        if self.tokenizer.current_token == ".":
            if self.symbolTable.kindOf(name) is not None:                 
                if self.symbolTable.kindOf(name) != self.className:
                    self.push_term(name)
                else:
                    self.push_term("this")
                name = self.symbolTable.typeOf(name)
                nArgs += 1
            self.check_token(".")
            name = name + "." + self.tokenizer.current_token
            self.check_identifier("used", "function")
        else:
            self.push_term("this")
            name = self.className + "." + name
            nArgs += 1
        self.check_token("(")
        nArgs += self.compile_expression_list()
        self.check_token(")")
        self.writer.write_call(name, nArgs)


    def compile_expression_list(self):
        """
        Compiles an expression list.
        """
        num = 0
        if self.tokenizer.current_token != ")":
            self.compile_expression()
            self.push_term(self.terms.pop())
            num = 1
        while self.tokenizer.current_token != ")":
            self.check_token(",")
            self.compile_expression()
            self.push_term(self.terms.pop())
            num += 1
        return num

                                              

