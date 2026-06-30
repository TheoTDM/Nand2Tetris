class VMWriter:

    def __init__(self, outputFilepath):
        self.VMFile = open(outputFilepath, "w+")

    def write_push(self, segment, index):
        print("push " + segment.lower() + " " + str(index), file = self.VMFile)

    def write_pop(self, segment, index):
        print("pop " + segment.lower() + " " + str(index), file = self.VMFile)

    def write_arithmetic(self, command):
        print(command.lower(), file = self.VMFile)

    def write_label(self, label):
        print("label " + label, file = self.VMFile)

    def write_goto(self, label):
        print("goto " + label, file = self.VMFile)

    def write_if(self, label):
        print("if-goto " + label, file = self.VMFile)

    def write_call(self, name, nArgs):
        print("call " + name + " " + str(nArgs), file = self.VMFile)

    def write_function(self, name, nLocals):
        print("function " + name + " " + str(nLocals), file = self.VMFile)

    def write_return(self):
        print("return", file = self.VMFile)

    def close(self):
        self.VMFile.close()
        return
