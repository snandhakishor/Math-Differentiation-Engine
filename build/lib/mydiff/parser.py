from .tokenizer import tokenize

func = ['sin', 'cos', 'log', 'tan', 'sec', 'cosec', 'cot', 'arctan', 'arcsin', 'arccos', 'exp']
operators = ['+', '-', '*', '/', '^']
precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}


def decimal(d):
    try:
        float(d) or float(d.lstrip('-'))
        return True
    except:
        return False


def parse(char_list):
    stack = []
    output = []
    for char in char_list:
        if (char.isalnum() or char.lstrip('-').isalnum() or decimal(char)) and char not in func:
            output.append(char)
        if char in operators:
            while stack and stack[-1] in operators and precedence[stack[-1]] >= precedence[char]:
                output.append(stack[-1])
                stack.pop()
            stack.append(char)

        if char in func:
            stack.append(char)

        if char == '(':
            stack.append(char)
        if char == ')':
            while stack and stack[-1] != '(':
                output.append(stack[-1])
                stack.pop()
            else:
                stack.pop()
            if stack and stack[-1] in func:
                output.append(stack[-1])
                stack.pop()
    while stack:
        output.append(stack[-1])
        stack.pop()
    return output

