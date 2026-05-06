import string

digits = list(string.digits)
special_chars = list("*/+-")

def get(l, p, o):
    if p+o<len(l) and p+o>=0:
        return l[p+o]
    else:
        return None

def get_parenthesis(text):
    open_par_counter = 0
    inside = ""
    for i, char in enumerate(text):
        if char == "(":
            if i != 0:
                inside += char
            open_par_counter += 1
        elif char == ")": 
            open_par_counter -= 1
            if open_par_counter == 0 and i != 0:
                return inside, i
            else:
                inside += char
        else:
            inside += char
                
def print_tree(root, identation_level=0):
    for i in root.tokens:
        if type(i) == type(Expression("")): 
            print_tree(i, identation_level+1)
        else:
            print("  "*identation_level, i, end="")
            print("")

class Expression:
    def __init__(self, text, is_root=False):
        self.text = text
        self.tokens = []
        skip = 0
        number = ""
        is_currently_num = False
        if is_root:
            if not self.validate():
                return  
        for i, char in enumerate(text):
            if skip != 0:
                skip -= 1
                continue
            if char in digits:
                number+=char
                is_currently_num = True                   
            else:
                if is_currently_num:
                    self.tokens.append(number)
                    number = ""
                if char in special_chars:
                    self.tokens.append(char)
                elif char == "(":
                    inside, skip = get_parenthesis(self.text[i:])
                    self.tokens.append(Expression(inside))                       
                    
                is_currently_num = False
        if is_currently_num:
            self.tokens.append(number)

    def solve(self):
        ret = []
        eq_done = False
        for char in special_chars:
            for i, token in enumerate(self.tokens):
                if not eq_done:
                    if token == char:
                        eq_done = True
                        if token == "*":
                            ret.append(int(self.tokens[i-1])*int(self.tokens[i+1]))
                        elif token == "/":
                            ret.append(int(self.tokens[i-1])/int(self.tokens[i+1]))
                        elif token == "+":
                            ret.append(int(self.tokens[i-1])+int(self.tokens[i+1]))
                        elif token == "-":
                            ret.append(int(self.tokens[i-1])-int(self.tokens[i+1])) 
                        del self.tokens[i-1], self.tokens[i-1], self.tokens[i-1]
                        self.tokens.insert(i-1,ret[0])  
        if len(self.tokens) == 1:
            return self.tokens
        else:
            return self.solve()

    def validate(self):
        print("Validation...")
        if self.text.count("(") != self.text.count(")"):
            print("Invalid syntax: opening and closing parenthesis don't match")
            return False
        for i, char in enumerate(self.text):
            if char in special_chars:  
                left, right = get(self.text, i, -1), get(self.text, i, 1) 
                if not (left in digits+list("()") and right in digits+list("()")):
                    print(f"Invalid syntax at char: {i}")
                    return False
        print("Validation successfull")
        return True

class Interpreter:
    def __init__(self):
        pass
    def start(self, root):
        for i, token in enumerate(root.tokens):
            if type(token) == type(Expression("")): 
                root.tokens[i] = self.start(token)
        for i, token in enumerate(root.tokens): 
            return root.solve()[0]

while(True):
    inp = input("Enter expression: ")
    if inp == "q":break
    x = Expression(inp, True)
    print(inp)
    print_tree(x)
    interpreter = Interpreter() 
    print(interpreter.start(x))





