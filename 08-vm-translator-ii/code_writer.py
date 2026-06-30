import os
from typing import List


class CodeWriter:

    SEGMENT_DICT = {
        "local": "LCL",
        "argument": "ARG",
        "this": "THIS",
        "that": "THAT",}
    
    OPERATOR_DICT = {"eq": "JEQ",
                     "lt": "JLT",
                     "gt": "JGT"}

    def __init__(self, path: str):
        self.asm_file = open(path, "w")
        self.file_name = os.path.basename(path).split(".")[0]
        self.label_counter = 0
    
    def set_file_name(self, file_name: str):
        self.file_name = os.path.basename(file_name).split(".")[0]

    def write_arithmetic(self, command: str):
        methods_mapping = {
            "lt": self.lt_translation,
            "gt": self.gt_translation,
            "eq": self.eq_translation,
            "add": self.add_translation,
            "sub": self.sub_translation,
            "neg": self.neg_translation,
            "or": self.or_translation,
            "and": self.and_translation,
            "not": self.not_translation,
        }
        asm_output = methods_mapping[command]()
        self._write_list_as_asm(asm_output)

    def write_push_pop(self, command: str, segment: str, arg2: int):
        push_pop_method_mapping = {"push": self.push_translation, "pop": self.pop_translation}
        asm_output = push_pop_method_mapping[command](segment, arg2)
        self._write_list_as_asm(asm_output)
    
    def write_branches(self, command:str ,arg1: str): # from main
        methods_mapping = {
            "label": self.label_translation,
            "goto": self.goto_translation,
            "if-goto": self.if_goto_translation,
        }
        asm_output = methods_mapping[command](arg1)
        self._write_list_as_asm(asm_output)
        
    def write_functions(self, **kwargs): #w_f(command=call, arg1=arg1, arg2=arg2)
        methods_mapping = {}
        if kwargs["command"] == "call":
            asm_output = self.call_translation(kwargs["arg1"], kwargs["arg2"])
        elif kwargs["command"] == "function":
            asm_output = self.function_translation(kwargs["arg1"], kwargs["arg2"])
        else:             #kwargs["command"] == "return":
            asm_output = self.return_translation()
        self._write_list_as_asm(asm_output)
    
    def _write_list_as_asm(self, commands_list: List[str]):
        self.asm_file.write("\n".join(commands_list) + "\n")

    def close(self):
        self.asm_file.close()

    def push_translation(self, segment: str, arg2: int) -> List[str]:
        """
        push commands 
        """
        if segment == "constant":
            return [f"@{arg2}",
                    "D=A",
                    "@SP",
                    "A=M",
                    "M=D",
                    "@SP",
                    "M=M+1",
                    ]
        elif segment == "static":
            return [
                f"@{self.file_name}.{arg2}",
                "D=M",
                "@SP",
                "A=M",
                "M=D",
                "@SP",
                "M=M+1",
            ]
        elif segment == "temp":
            return [f"@{arg2 + 5}",
                    "D=M",
                    "@SP",
                    "A=M",
                    "M=D",
                    "@SP",
                    "M=M+1",
                    ]
        elif segment == "pointer":
            return [
                f"@{'THIS' if arg2 == 0 else 'THAT'}",
                "D=M",
                "@SP",
                "A=M",
                "M=D",
                "@SP",
                "M=M+1",
            ]
        #push segment
        else:
            seg_asm = self.SEGMENT_DICT[segment]
            return [
                f"@{arg2}",
                "D=A",
                f"@{seg_asm}",
                "D=D+M",
                "A=D",
                "D=M",
                "@SP",
                "A=M",
                "M=D",
                "@SP",
                "M=M+1",
            ]

    def pop_translation(self, segment: str, arg2: int) -> List[str]:
        """
        pop commands 
        """
        if segment == "static":
            return ["@SP",
                    "M=M-1",
                    "A=M",
                    "D=M",
                    f"@{self.file_name}.{arg2}",
                    "M=D",
                    ]
        elif segment == "temp":
            return [
                "@SP",
                "M=M-1",
                "A=M",
                "D=M",
                f"@{arg2 + 5}",
                "M=D",
            ]
        elif segment == "pointer":
            return [
                "@SP",
                "M=M-1",
                "A=M",
                "D=M",
                f"@{'THIS' if arg2 == 0 else 'THAT'}",
                "M=D",
            ]
        else:
            seg_asm = self.SEGMENT_DICT[segment]
            return [
                f"@{arg2}",
                "D=A",
                f"@{seg_asm}",
                "A=M",
                "D=D+A",
                "@R10",
                "M=D",
                "@SP",
                "M=M-1",
                "A=M",
                "D=M",
                "@R10",
                "A=M",
                "M=D",
            ]

    def add_translation(self) -> List[str]:
        """
        'add' commands 
        """
        return [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
            "@SP",
            "M=M-1",
            "A=M",
            "M=D+M",
            "@SP",
            "M=M+1",
        ]

    def sub_translation(self) -> List[str]:
        """
        'sub' commands 
        """
        return [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
            "@SP",
            "M=M-1",
            "A=M",
            "M=M-D",
            "@SP",
            "M=M+1",
        ]

    def neg_translation(self) -> List[str]:
        """
        'negate' commands 
        """
        return ["@SP",
                "M=M-1",
                "A=M",
                "D=M",
                "M=M-D",
                "M=M-D",
                "@SP",
                "M=M+1",
                ]

    def or_translation(self) -> List[str]:
        """
        'or' commands 
        """
        return [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
            "@SP",
            "M=M-1",
            "A=M",
            "M=D|M",
            "@SP",
            "M=M+1",
        ]

    def and_translation(self) -> List[str]:
        """
        'and' commands 
        """
        return [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
            "@SP",
            "M=M-1",
            "A=M",
            "M=D&M",
            "@SP",
            "M=M+1",
        ]

    def not_translation(self) -> List[str]:
        """
        'not' commands 
        """
        return ["@SP",
                "M=M-1",
                "A=M",
                "M=!M",
                "@SP",
                "M=M+1",
                ]
        
    def lt_translation(self):
        return self.comparison("lt")

    def gt_translation(self):
        return self.comparison("gt")

    def eq_translation(self):
        return self.comparison("eq")

    def comparison(self, command: str) -> List[str]:
        """
        compare operators: lt, gt, eq
        """
        self.label_counter += 1
        return [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
            "@SP",
            "M=M-1",
            "A=M",
            "D=M-D",
            f"@TRUE{self.label_counter}",
            f"D;{self.OPERATOR_DICT[command]}",
            f"(FALSE{self.label_counter})",
            "@SP",
            "A=M",
            "M=0",
            "@SP",
            "M=M+1",
            f"@CONT{self.label_counter}",
            "0;JMP",
            f"(TRUE{self.label_counter})",
            "@SP",
            "A=M",
            "M=-1",
            "@SP",
            "M=M+1",
            f"@CONT{self.label_counter}",
            "0;JMP",
            f"(CONT{self.label_counter})",
        ]

#project 8

    def label_translation(self, arg1):
        return [f"({arg1})"]
            
    def goto_translation(self, arg1):
        return [
            f"@{arg1}",
            "0;JMP",
        ]
    
    def if_goto_translation(self, arg1):
        #checks if its less the zero for True=-1 if yes jimp
        return [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
            f"@{arg1}",
            "D;JNE",
        ]
    
    def push_segment(self, segment: str):
        return [
            f"@{segment}",
            "D=M",
            "@SP",
            "A=M",
            "M=D",
            "@SP",
            "M=M+1",
        ]    
    
    def call_translation(self, arg1, arg2):
        self.label_counter += 1
        return_label = f"{arg1}{self.label_counter}"
        # Push return address label
        instructions = [
                    f"@{return_label}",
                    "D=A",
                    "@SP",
                    "A=M",
                    "M=D",
                    "@SP",
                    "M=M+1",
                ]
        # Push segment frame
        segments = ["LCL", "ARG", "THIS", "THAT"]
        for segment in segments:
            instructions += self.push_segment(segment)
        instructions += [
            #ARG = SP - 5 -nArgs
            "@SP",
            "D=M",
            f"@{arg2 + 5}",
            "D=D-A",
            "@ARG",
            "M=D",
            #LCL = SP
            "@SP",
            "D=M",
            "@LCL",
            "M=D",
        ]
        #goto
        instructions += self.goto_translation(arg1)
        #return label
        instructions += self.label_translation(return_label)
        return instructions
    
    def function_translation(self, arg1, arg2):
        instructions = []
        #add function label
        instructions += self.label_translation(arg1)
        #push a 0 for each argv
        for i in range(arg2):
            instructions += ["@SP",
                            "A=M",
                            "M=0",
                            "@SP",
                            "M=M+1",
                            ]
        return instructions
        
    def return_translation(self):
        return [
                #endFrame = LCL
                "@LCL",
                "D=M",
                "@R9", #endFrame
                "M=D",
                #retAddr = endframe-5
                "@5",
                "A=D-A",
                "D=M",
                "@R10", #retAddr
                "M=D",
                #arg=pop
                "@SP",
                "M=M-1",
                "A=M",
                "D=M",
                "@ARG",
                "A=M",
                "M=D",
                #SP = ARG + 1   RELOOK
                "@ARG",
                "D=M",
                "@SP",
                "M=D+1",
                # THAT = endFrame - 1
                "@1",
                "D=A",
                "@R9",
                "M=M-D",
                "A=M",
                "D=M",
                "@THAT",
                "M=D",
                # THIS = endFrame - 2
                "@1",
                "D=A",
                "@R9",
                "M=M-D",
                "A=M",
                "D=M",
                "@THIS",
                "M=D",
                # ARG = endFrame - 3
                "@1",
                "D=A",
                "@R9",
                "M=M-D",
                "A=M",
                "D=M",
                "@ARG",
                "M=D",
                # LCL = endFrame - 4
                "@1",
                "D=A",
                "@R9",
                "M=M-D",
                "A=M",
                "D=M",
                "@LCL",
                "M=D",
                #goto retAddr
                "@R10",
                "A=M",
                "0;JMP",
            ] 

    def bootstrap_translation(self):
        return [
            "@256",
            "D=A",
            "@SP",
            "M=D",
            ] + self.call_translation("Sys.init", 0)
        
    
    
    
    
    
    
    