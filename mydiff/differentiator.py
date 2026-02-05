from .tokenizer import tokenize
from .parser import parse
from .astnodes import to_tree
from .differentiation import diff
from .simplifier import simplify
from .formatter import to_infix

def differentiate(expr):
    try:
        tokens = tokenize(expr)
        postfix = parse(tokens)
        nodes = to_tree(postfix)
        diff_node = diff(nodes)
        simplified = simplify(diff_node)
        result = to_infix(simplified)
        return result
    except IndexError:
        raise ValueError from None
