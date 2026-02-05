from .simplifier import simplify

func=['sin','cos','log','tan','sec','cosec','cot','arctan','arcsin','arccos','exp']
operators=['+','-','*','/','^']

def to_infix(node):
    if node is None:
        return "Give proper input"
    if node.right is None and node.left is None:
        return str(node.value)
    if node.value in func:
            return f"{node.value}({to_infix(node.left)})"


    if node.value in operators:
        left_exp = to_infix(node.left) if node.left else ''
        right_exp = to_infix(node.right) if node.right else ''
        if node.value == '+' or node.value == '-':
            return f"(({left_exp}){node.value}({right_exp}))"
        else:
            return f"({left_exp}{node.value}{right_exp})"
