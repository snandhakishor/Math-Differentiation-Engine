from .astnodes import to_tree
func=['sin','cos','log','tan','sec','cosec','cot','arctan','arcsin','arccos','exp']
operators=['+','-','*','/','^']

class Nodes:
    def __init__(self,value,left=None,right=None):
        self.value = value
        self.right = right
        self.left = left

def decimal(d):
    try:
        float(d) or float(d.lstrip('-'))
        return True
    except:
        return False


def diff(node):
    if node is None:
        return None
    if (node.value.isalpha() or node.value.lstrip('-').isalpha())and (node.value not in func):
        return Nodes('1')
    elif decimal(node.value):
        return Nodes('0')
    elif node.value in func:
        if node.value =='sin':
            return Nodes(value='*',left=Nodes('cos',left=node.left), right=diff(node.left))
        elif node.value == 'cos':
            return Nodes('*',left=Nodes('*',Nodes('-1'),Nodes('sin',node.left)), right=diff(node.left))
        elif node.value == 'log':
            return Nodes('*',left=diff(node.left),right=Nodes('/',Nodes('1'),right=node.left))
        elif node.value == 'tan':
            return Nodes('*',Nodes('^',Nodes('sec',node.left),Nodes('2')),diff(node.left))
        elif node.value=='sec':
            return Nodes('*',Nodes('*',Nodes('sec',node.left),Nodes('tan',node.left)),
                         diff(node.left))
        elif node.value == 'cot':
            return Nodes('*',Nodes('*',Nodes('^',Nodes('cosec',node.left),Nodes('2')),
                                   diff(node.left)),Nodes('-1'))
        elif node.value == 'cosec':
            return Nodes('*',Nodes('*',Nodes('cosec',node.left),Nodes('*',
                   Nodes('cot',node.left),diff(node.left))),Nodes('-1'))
        elif node.value == 'arctan':
            return Nodes('*',Nodes('/',Nodes('1'),Nodes('+',Nodes('1'),
                   Nodes('^',node.left,Nodes('2')))),diff(node.left))
        elif node.value == 'arcsin':
            return Nodes('*',diff(node.left),Nodes('/',Nodes('1'),Nodes('^',Nodes('-',Nodes('1'),
                    Nodes('^',node.left,Nodes('2'))),Nodes('1/2'))))
        elif node.value == 'arccos':
            return Nodes('*',diff(node.left),Nodes('/',Nodes('-1'),Nodes('^',Nodes('-',Nodes('1'),
                   Nodes('^',node.left,Nodes('2'))),Nodes('1/2'))))
        elif node.value == 'exp':
            return Nodes('*',diff(node.left),Nodes('exp',node.left))



    elif node.value in operators:
        if node.value == '*':
            return Nodes('+',left=Nodes('*',diff(node.left),node.right),right=Nodes('*',node.left,diff(node.right)))
        elif node.value=='/':
            return Nodes(value='/',left=Nodes(value='-',left=Nodes(value='*',left=diff(node.left),right=node.right),right=Nodes(value='*',left=node.left,
                        right=diff(node.right))),right=Nodes('^',node.right,Nodes('2')))
        elif node.value=='+':
            return Nodes('+',diff(node.left), diff(node.right))
        elif node.value=='-':
            return Nodes('-',diff(node.left),diff(node.right))
        elif node.value=='^':
            return Nodes('*',diff(node.left),Nodes('*',node.right,Nodes('^',node.left,
                            Nodes(str(float(node.right.value)-1)))))


