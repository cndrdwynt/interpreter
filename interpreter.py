import sys

# Read arguments
program_filepath = sys.argv[1]

###########################
#     Tokenize Program
###########################

# Read file lines
program_lines = []
with open(program_filepath, "r") as program_file:
    for line in program_file.readlines():
        # Remove comment line
        line = line.split("#")[0].strip()
        if not line:
            continue
        program_lines.append(line)

program = []
token_counter = 0
label_tracker = {}

for line in program_lines:
    parts = line.split(" ")
    opcode = parts[0]

    # Check if it's a label
    if opcode.endswith(":"):
        label_tracker[opcode[:-1]] = token_counter
        continue

    # Store opcode token
    program.append(opcode)
    token_counter += 1

    # Handle each opcode
    if opcode == "peyuk":  # PUSH
        number = int(parts[1])
        program.append(number)
        token_counter += 1
    elif opcode == "ngueng":  # PRINT
        string_literal = ' '.join(parts[1:])[1:-1]
        program.append(string_literal)
        token_counter += 1
    elif opcode == "pweese.yya.0":  # JUMP.EQ.0
        label = parts[1]
        program.append(label)
        token_counter += 1
    elif opcode == "eum.janan.0":  # JUMP.GT.0
        label = parts[1]
        program.append(label)
        token_counter += 1

###########################
#     Create Stack
###########################

class Stack:
    def __init__(self, size):
        self.buf = [0] * size
        self.sp = -1

    def push(self, number):
        self.sp += 1
        self.buf[self.sp] = number

    def pop(self):
        if self.sp == -1:
            raise IndexError("Stack is empty.")
        number = self.buf[self.sp]
        self.sp -= 1
        return number

    def top(self):
        if self.sp == -1:
            raise IndexError("Stack is empty.")
        return self.buf[self.sp]

###########################
#     Interpret Program
###########################

def btd(binary_str):
    return int(binary_str, 2)

def dtb(decimal_num):
    return bin(decimal_num).replace("0b", "")

def otd(octal_str):
    return int(octal_str, 8)

def dto(decimal_num):
    return oct(decimal_num).replace("0o", "")

def htd(hex_str):
    return int(hex_str, 16)

def dth(decimal_num):
    return hex(decimal_num).replace("0x", "")

pc = 0
stack = Stack(256)

while pc < len(program) and program[pc] != "boweh":  # HALT
    opcode = program[pc]
    pc += 1

    if opcode == "peyuk":  # PUSH
        number = program[pc]
        pc += 1
        stack.push(number)
    elif opcode == "hayyie":  # POP
        stack.pop()
    elif opcode == "lwagi":  # ADD
        a = stack.pop()
        b = stack.pop()
        stack.push(a + b)
    elif opcode == "cedih":  # SUB
        a = stack.pop()
        b = stack.pop()
        stack.push(b - a)
    elif opcode == "ngueng":  # PRINT
        string_literal = program[pc]
        pc += 1
        print(string_literal)
    elif opcode == "bwaca":  # READ
        number = int(input())
        stack.push(number)
    elif opcode == "bwaca.str":  # READ
        number = input()
        stack.push(number)
    elif opcode == "pweese.yya.0":  # JUMP.EQ.0
        number = stack.top()
        if number == 0:
            label = program[pc]
            if label in label_tracker:
                pc = label_tracker[label]
            else:
                raise KeyError(f"Label '{label}' not found.")
        else:
            pc += 1
    elif opcode == "eum.janan.0":  # JUMP.GT.0
        number = stack.top()
        if number > 0:
            label = program[pc]
            if label in label_tracker:
                pc = label_tracker[label]
            else:
                raise KeyError(f"Label '{label}' not found.")
        else:
            pc += 1
    elif opcode == "BTD":
        binary_str = stack.pop()
        decimal_value = btd(binary_str)
        print(f"{decimal_value}")
        stack.push(str(decimal_value))
    elif opcode == "BTH":  
        binary_str = stack.pop()
        decimal_value = btd(binary_str)
        hex_value = dth(decimal_value)
        print(f"{hex_value}")
        stack.push(hex_value)
    elif opcode == "BTO":  
        binary_str = stack.pop()
        decimal_value = btd(binary_str)
        octal_value = dto(decimal_value)
        print(f"{octal_value}")
        stack.push(octal_value)
    elif opcode == "DTB":  
        decimal_num = int(stack.pop())
        binary_value = dtb(decimal_num)
        print(f"{binary_value}")
        stack.push(binary_value)  
    elif opcode == "DTH":  
        decimal_num = int(stack.pop())
        hex_value = dth(decimal_num)  
        print(f"{hex_value}")
        stack.push(hex_value)  
    elif opcode == "DTO":  
        decimal_num = int(stack.pop())  
        octal_value = dto(decimal_num)  
        print(f"{octal_value}")
        stack.push(octal_value)  
    elif opcode == "HTB":  
        hex_str = stack.pop()  
        decimal_value = htd(hex_str) 
        binary_value = dtb(decimal_value)  
        print(f"{binary_value}")
        stack.push(binary_value)  
    elif opcode == "HTD":  
        hex_str = stack.pop()  
        decimal_value = htd(hex_str)  
        print(f"{decimal_value}")
        stack.push(str(decimal_value))  
    elif opcode == "HTO":  
        hex_str = stack.pop()  
        decimal_value = htd(hex_str)  
        octal_value = dto(decimal_value)  
        print(f"{octal_value}")
        stack.push(octal_value)  
    elif opcode == "OTB":  
        octal_str = stack.pop()  
        decimal_value = otd(octal_str)  
        binary_value = dtb(decimal_value)  
        print(f"{binary_value}")
        stack.push(binary_value)  
    elif opcode == "OTD": 
        octal_str = stack.pop()  
        decimal_value = otd(octal_str)  
        print(f"{decimal_value}")
        stack.push(str(decimal_value))  
    elif opcode == "OTH":  
        octal_str = stack.pop()  
        decimal_value = otd(octal_str)  
        hex_value = dth(decimal_value)  
        print(f"{hex_value}")
        stack.push(hex_value)  
    elif opcode == "soowwy":
        print("oh no soowwy yya")
        print("thamu janan cedih yya")
        print(" ^   ^ ")
        print("( o o )")
        print("(  w  )")
