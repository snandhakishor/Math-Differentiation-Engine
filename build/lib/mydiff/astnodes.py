from .parser import parse
func=['sin','cos','log','tan','sec','cosec','cot','arctan','arcsin','arccos','exp']
operators=['+','-','*','/','^']

def decimal(d):
    try:
        float(d) or float(d.lstrip('-'))
        return True
    except:
        return False

class Nodes:
    def __init__(self,value,left=None,right=None):
        self.value = value
        self.right = right
        self.left = left

def to_tree(postfix):
    new_stack=[]
    try:
        for tokens in postfix:
            if (tokens.isalnum() or tokens.lstrip('-').isalnum() or decimal(tokens)) and tokens not in func:
                node = Nodes(tokens)
                new_stack.append(node)
            elif tokens in operators:
                right =new_stack.pop()
                left = new_stack.pop()
                node = Nodes(value=tokens,left=left, right=right)
                new_stack.append(node)
            elif tokens in func:
                node = Nodes(value=tokens,left=new_stack.pop())
                new_stack.append(node)
        return new_stack.pop()
    except:
        print('invalid input')
