import re as r
def tokenize(inp):
    exp = r'-?\d+(?:\.\d+)?|[a-zA-Z_]\w*|[+\-*/^()]'
    char_list = r.findall(exp,inp)
    return char_list
