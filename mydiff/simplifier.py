from .differentiation import diff

func=['sin','cos','log','tan','sec','cosec','cot','arctan','arcsin','arccos','exp']
operators=['+','-','*','/','^']

class Nodes:
    def __init__(self,value,left=None,right=None):
        self.value = value
        self.right = right
        self.left = left


def simplify(node):
    if node is None:
        return None
    if node.left:
        node.left=simplify(node.left)
    if node.right:
        node.right=simplify(node.right)
    if node.value in operators:
        if node.value == '+':
            if node.left.value == '0' or node.right.value == '0':
                if node.right.value=='0':
                    node = node.left
                else:
                    node = node.right
        elif node.value == '-':
            if node.right.value == '0':
                node = node.left
        elif node.value == '*':
            if node.left.value =='0' or node.right.value == '0':
                node = Nodes('0')
            elif node.left.value == '1' or node.right.value == '1':
                node = node.right if node.left.value == '1' else node.left
            if node.left and node.left.right and node.right and node.left.right.value == node.right.value:
                node= node.left.left
            if node.left and node.right and node.right.right and node.left.value == node.right.right.value:
                node = node.right.left
        elif node.value == '/':
            if node.right.value=='1':
                node = node.left
            if node.left.value == '*':
                if node.left and node.left.left and node.right and node.left.left.value == node.right.value:
                    node =  node.left.right
                if node.left and node.left.right and node.right and node.left.right.value == node.right.value:
                    node = node.left.left
            if node.right.value == '*':
                if node.right and node.right.left and node.left.value == node.right.left.value:
                    node = Nodes('/',Nodes('1'),node.right.right)
                if node.right.right.value == node.left.value:
                    node = Nodes('/',Nodes('1'),node.right.left)
        elif node.value == '^':
            if float(node.right.value) == float(1):
                node = node.left
    return node
