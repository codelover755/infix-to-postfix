class Stack:
    def __init__(self):
        self.list = []
    
    def push(self, item):
        self.list.append(item)

    def pop(self):
        if len(self.list) > 0:
            return self.list.pop()
        else:
            print("No items in stack")
            return None
    
    def top(self):
        if len(self.list) > 0:
            return self.list[-1]
        else:
            print("No items in stack")
            return None
    
    def size(self):
        return len(self.list)

    def display(self):
        print(self.list)

def converter(expression):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    stack = Stack()
    output = []

    for token in expression:
        if token.isalnum():  
            output.append(token)
        elif token == '(':  
            stack.push(token)
        elif token == ')':  
            while stack.size() > 0 and stack.top() != '(':
                output.append(stack.pop())
            stack.pop() 
        else: 
            while (stack.size() > 0 and stack.top() != '(' and
                   precedence.get(token, 0) <= precedence.get(stack.top(), 0)):
                output.append(stack.pop())
            stack.push(token)

    
    while stack.size() > 0:
        output.append(stack.pop())

    return ''.join(output)


a = input("Type a valid expression")

num = converter(a)

print(num)

