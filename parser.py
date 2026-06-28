class Parser():
    def __init__(self, filename):
        self.filename = open(filename)
        self.lines = []
        for line in self.filename.readlines():
            x = line.strip()
            if len(x) == 0 or x[0] == "/" :
                continue
            elif "/" in x:
                index = x.find("/")
                self.lines.append(x[:index].strip())
            else:
                self.lines.append(x)
        self.numOfLines = len(self.lines)
        self.correntLine = 0

    def hasMoreLines(self):
        if self.correntLine == self.numOfLines:
            return False
        self.correntLine += 1
        return True

    def advance(self):
        return self.lines[self.correntLine-1]

    def instractionType(self, command):
        if command[0] == "@":
            return "A"
        elif command[0] == "(":
            return "L"
        return "C"
        
    def symbol(self, command):
        return command[1:]
        
    def dest(self, command): 
        if "=" in command:
            return command[:command.find("=")]
        else:
            return "null"

    def comp(self, command):
        if "=" in command and ";" in command:
            return command[command.find("=")+1:command.find(";")]
        elif ";" in command:
            return command[:command.find(";")]
        elif "=" in command:
            return command[command.find("=")+1:]
        else:
            return command

    def jmp(self, command):
        if ";" in command:
            return command[command.find(";")+1:]
        else: 
            return "null"