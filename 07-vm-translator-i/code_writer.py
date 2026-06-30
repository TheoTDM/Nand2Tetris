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
        self.path = path
        self.file_name = os.path.basename(self.path).split(".")[0]
        self.label_counter = 0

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
