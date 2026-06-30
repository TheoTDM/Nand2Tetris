import re
from JackTokenizer import *

op_list = ["+", "-", "=", "&lt;", "&gt;", "/", "*", "|", "&amp;"]

class CompilationEngine:
    
    def __init__(self, tokenized_file, output_file):
        self.tokenized_file = tokenized_file
        self.output_file = output_file
        self.tabs = 0
        
    def write_to_file(self, line):
        self.output_file.write(("  " * self.tabs) + line + "\n")
        
    def read_tokenized_line(self):
        return self.tokenized_file.readline().replace("\n","")
    
    def compile_while(self):
        self.write_to_file("<whileStatement>")          #while
        self.tabs += 1
        self.write_to_file(self.read_tokenized_line()) #<keyword> while </keyword>
        self.write_to_file(self.read_tokenized_line())   #<symbol> ( </symbol>
        self.compile_expression()
        self.write_to_file(self.read_tokenized_line())   #<symbol> ) </symbol>
        self.write_to_file(self.read_tokenized_line())   #<symbol> { </symbol>
        
        self.compile_statments()
        
        self.write_to_file(self.read_tokenized_line())   #<symbol> } </symbol>
        self.tabs -= 1
        self.write_to_file("</whileStatement>")
        
        
    
    def compile_if(self):
        self.write_to_file("<ifStatement>")          #if
        self.tabs += 1
        self.write_to_file(self.read_tokenized_line()) #<keyword> if </keyword>
        self.write_to_file(self.read_tokenized_line())   #<symbol> ( </symbol>
        self.compile_expression()
        self.write_to_file(self.read_tokenized_line())   #<symbol> ) </symbol>
        self.write_to_file(self.read_tokenized_line())   #<symbol> { </symbol>
        
        self.compile_statments()
        
        self.write_to_file(self.read_tokenized_line())   #<symbol> } </symbol>
        if self.check_next_token() == "else":
            self.write_to_file(self.read_tokenized_line()) #<keyword> else </keyword>
            self.write_to_file(self.read_tokenized_line())   #<symbol> { </symbol>
            
            self.compile_statments()
            
            self.write_to_file(self.read_tokenized_line())   #<symbol> } </symbol>
        #self.write_to_file(self.read_tokenized_line())   #<symbol> } </symbol>
        self.tabs -= 1
        self.write_to_file("</ifStatement>")
      
        
        
    def compile_let(self):
        self.write_to_file("<letStatement>") 
        self.tabs += 1
        self.write_to_file(self.read_tokenized_line()) # let
        while self.check_next_token() not in ["=", ";"]:
            if self.check_next_token() == "[":
                self.write_to_file(self.read_tokenized_line())  #[
                self.compile_expression()
            self.write_to_file(self.read_tokenized_line())  #]    
        if self.check_next_token() == "=":
            self.write_to_file(self.read_tokenized_line()) # =
            self.compile_expression()
        self.write_to_file(self.read_tokenized_line()) # ;
        self.tabs -= 1
        self.write_to_file("</letStatement>") 
        
        
    def compile_return(self):
        self.write_to_file("<returnStatement>") 
        self.tabs += 1
        self.write_to_file(self.read_tokenized_line()) # return
        if self.check_next_token() != ";":
            self.compile_expression()
        self.write_to_file(self.read_tokenized_line()) # ;
        self.tabs -= 1
        self.write_to_file("</returnStatement>")
   
    
   
    def compile_do(self):
        self.write_to_file("<doStatement>") 
        self.tabs += 1
        while (token := self.check_next_token()) != ";":
            if token == "(":
                self.write_to_file(self.read_tokenized_line())
                self.compile_expression_list()
            else:
                self.write_to_file(self.read_tokenized_line())
        self.write_to_file(self.read_tokenized_line())
        self.tabs -= 1
        self.write_to_file("</doStatement>")
     
        
    
    def compile_term(self): 
        self.write_to_file("<term>")
        self.tabs += 1
        # unaryOp term
        if self.check_next_token() in ["-", "~"]:
            self.write_to_file(self.read_tokenized_line())
            self.compile_term()
        #(expression)
        elif self.check_next_token() == "(":
            self.write_to_file(self.read_tokenized_line())  # (
            self.compile_expression()
            self.write_to_file(self.read_tokenized_line())  # )
        # VarName[expression]
        elif self.check_next_next_token() == "[":
            self.write_to_file(self.read_tokenized_line())  # VarName
            self.write_to_file(self.read_tokenized_line())  # [
            self.compile_expression()
            self.write_to_file(self.read_tokenized_line())  # ]
        elif self.check_next_next_token() in ["(", "."]:
            self.compile_subroutine_call()
        # integer/string/keyword/varName
        else:
            self.write_to_file(self.read_tokenized_line())  
        self.tabs -= 1
        self.write_to_file("</term>")
     
    def compile_expression_list(self):
        self.write_to_file("<expressionList>")
        self.tabs += 1
        while self.check_next_token() != ")":
            self.compile_expression()
            if self.check_next_token() == ")":
                break
            self.write_to_file(self.read_tokenized_line())  # ,
        self.tabs -= 1
        self.write_to_file("</expressionList>")
            
    # def compile_subroutine_call(self):        
    #     self.write_to_file(self.read_tokenized_line())  #function name
    #     if self.check_next_token() == "(":
    #         self.write_to_file(self.read_tokenized_line())  # (
    #         self.compile_expression_list()
    #         self.write_to_file(self.read_tokenized_line())  # )
    #     elif self.check_next_token() == ".":
    #         self.write_to_file(self.read_tokenized_line())  # .
    #         self.compile_subroutine_call()             #check if correct!!!!!!!!!
    
    
    def compile_subroutine_call(self):        
        if self.check_next_next_token() == "(":
            self.write_to_file(self.read_tokenized_line())  # subroutine name
            self.write_to_file(self.read_tokenized_line())  # (    
            self.compile_expression_list()
            self.write_to_file(self.read_tokenized_line())  # )
        else:
            self.write_to_file(self.read_tokenized_line())  # class/var name
            self.write_to_file(self.read_tokenized_line())  # .
            self.write_to_file(self.read_tokenized_line())  # subroutine name
            self.write_to_file(self.read_tokenized_line())  # (
            self.compile_expression_list()
            self.write_to_file(self.read_tokenized_line())  # )
        
    def compile_expression(self):
        self.write_to_file("<expression>")
        self.tabs += 1
        self.compile_term()
        if self.check_next_token() in op_list:
            self.write_to_file(self.read_tokenized_line())
            self.compile_term()
        self.tabs -= 1 
        self.write_to_file("</expression>") 
        
        
    def check_next_token(self):
        current_pos = self.tokenized_file.tell()
        next_token = self.tokenized_file.readline().split()[1]
        self.tokenized_file.seek(current_pos)
        return next_token
    
    
    def check_next_next_token(self):
        current_pos = self.tokenized_file.tell()
        next_token = self.tokenized_file.readline()
        next_token = self.tokenized_file.readline().split()[1]
        self.tokenized_file.seek(current_pos)
        return next_token
        
    def check_next_type(self):
        current_pos = self.tokenized_file.tell()
        next_type = re.search(r'<(.*?)>', self.tokenized_file.readline()).group(1)
        self.tokenized_file.seek(current_pos)
        return next_type    
        
    def compile_var_dec(self):
        self.write_to_file("<varDec>")
        self.tabs += 1
        while self.check_next_token() != ";":
           self.write_to_file(self.read_tokenized_line()) # varName or ,
        self.write_to_file(self.read_tokenized_line()) # ;
        self.tabs -= 1
        self.write_to_file("</varDec>")
        
    def compile_class_var_dec(self):
        self.write_to_file("<classVarDec>")
        self.tabs += 1
        while self.check_next_token != ";":
           self.write_to_file(self.read_tokenized_line()) # varName or ,
        self.write_to_file(self.read_tokenized_line()) # ;
        self.tabs -= 1
        self.write_to_file("</classVarDec>")
        
    def compile_parameter_list(self):
        self.write_to_file("<parameterList>")
        self.tabs += 1
        while (self.check_next_token()) != ")":
            self.write_to_file(self.read_tokenized_line())
        self.tabs -= 1
        self.write_to_file("</parameterList>")
        
    def compile_statments(self):
        self.write_to_file("<statements>")
        self.tabs += 1
        dict_statement = {"let": self.compile_let,
                          "do": self.compile_do,
                          "while": self.compile_while,
                          "if": self.compile_if,
                          "return": self.compile_return
                          }
        while self.check_next_token() in dict_statement.keys():
        
            dict_statement[self.check_next_token()]()  # call the right function
        self.tabs -= 1
        self.write_to_file("</statements>")
        
    def compile_subroutine_body(self):
        self.write_to_file("<subroutineBody>")
        self.tabs += 1
        self.write_to_file(self.read_tokenized_line())  # {
        while self.check_next_token() == "var":
            self.compile_var_dec()
        
        self.compile_statments()
        
        self.write_to_file(self.read_tokenized_line())  # }
        self.tabs -= 1
        self.write_to_file("</subroutineBody>")
        
    def compile_class_var_dec(self):
        self.write_to_file("<classVarDec>")
        self.tabs += 1
        while self.check_next_token() != ";":
            self.write_to_file(self.read_tokenized_line())
        self.write_to_file(self.read_tokenized_line())    # ;
        self.tabs -= 1
        self.write_to_file("</classVarDec>")
    
    def compile_subroutine_dec(self):
        self.write_to_file("<subroutineDec>")
        self.tabs += 1
        self.write_to_file(self.read_tokenized_line())  # constructor/method/function
        self.write_to_file(self.read_tokenized_line()) # subroutine name
        self.write_to_file(self.read_tokenized_line()) # subroutine type
        self.write_to_file(self.read_tokenized_line()) # (
        self.compile_parameter_list()   # subroutine 
        self.write_to_file(self.read_tokenized_line()) # )
        self.compile_subroutine_body()
        self.tabs -= 1
        self.write_to_file("</subroutineDec>")
    
    
    def compile_class(self):
        self.read_tokenized_line() #read </tokens>
        self.write_to_file("<class>")
        self.tabs += 1
        self.write_to_file(self.read_tokenized_line())  #class
        self.write_to_file(self.read_tokenized_line())  #class name
        self.write_to_file(self.read_tokenized_line())  # {
        dict_compilers = {"field": self.compile_class_var_dec,
                          "static": self.compile_class_var_dec,
                          "function": self.compile_subroutine_dec,
                          "method": self.compile_subroutine_dec,
                          "constructor": self.compile_subroutine_dec,
                          "do": self.compile_do
                          }
        while self.check_next_token() in dict_compilers.keys():
            dict_compilers[self.check_next_token()]()
        self.write_to_file(self.read_tokenized_line())  # }
        self.tabs -= 1
        self.write_to_file("</class>")
        self.read_tokenized_line() #read </tokens>
        self.read_tokenized_line() #read empty line
        
        
        
        
        
        
        