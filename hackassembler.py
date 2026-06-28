import sys
from parser import Parser
from code_h import Code
from symbolTable import SymbolTable

def main():

    if len(sys.argv) < 2:
        print("Usage: python hackassembler.py filename")

    filename = sys.argv[1]
    fileToParse = Parser(filename)
    symbols = SymbolTable()
    
    index_of_real_commands = 0
    for line in range(len(fileToParse.lines)):
        label = fileToParse.lines[line]
        if label[0] == "(":
            symbols.addEntry(label[1:-1], index_of_real_commands)
        else:
            index_of_real_commands += 1
            

    c_command = Code()
    hack_f = open(f"{filename[:-4]}.hack", "w")
    while fileToParse.hasMoreLines():
        theNextCommand = fileToParse.advance()
        if fileToParse.instractionType(theNextCommand) == "A":
            symbol1 = fileToParse.symbol(theNextCommand)
            value = 0
            if symbol1.isdigit():
                value = int(symbol1)
            else:
                if symbols.contain(symbol1):                    
                    value = int(symbols.getAddress(symbol1))
                else:
                    symbols.addEntry(symbol1, symbols.num_of_vars)
                    value = symbols.num_of_vars
                    symbols.num_of_vars += 1

            binary_line = f"{value:016b}"
            hack_f.write(binary_line +"\n") 

        elif fileToParse.instractionType(theNextCommand) == "C":
            dest_command = c_command.dest(fileToParse.dest(theNextCommand))
            comp_command = c_command.comp(fileToParse.comp(theNextCommand))
            jmp_command = c_command.jmp(fileToParse.jmp(theNextCommand))
            hack_f.write("111"+comp_command+dest_command+jmp_command+"\n")
        
        else:
            continue

        
if __name__ == "__main__":
    main()        









